"""Order creation, access control, pricing, and status transitions."""

import json
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.database import get_db
from app.deps import get_current_user
from app.models import MenuItem, Order, OrderItem, User
from app.schemas import OrderCreate, OrderOut, OrderStatusUpdate
from app.routers.settings import load_settings


router = APIRouter(tags=["orders"])
RESTAURANT_TIMEZONE = ZoneInfo("Africa/Cairo")


def _money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _get_order(db: Session, order_id: int) -> Order:
    order = db.scalar(
        select(Order).options(selectinload(Order.items)).where(Order.id == order_id)
    )
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.post("/orders", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(
    payload: OrderCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    settings_data = load_settings(db)
    local_now = datetime.now(RESTAURANT_TIMEZONE)
    pickup_time = payload.pickupTime
    if pickup_time.tzinfo is None:
        pickup_time = pickup_time.replace(tzinfo=RESTAURANT_TIMEZONE)
    else:
        pickup_time = pickup_time.astimezone(RESTAURANT_TIMEZONE)
    if pickup_time < local_now.replace(second=0, microsecond=0):
        raise HTTPException(status_code=400, detail="Pickup time cannot be in the past")

    opening_hours = settings_data["openingHours"]
    opening = datetime.strptime(opening_hours["open"], "%H:%M").time()
    closing = datetime.strptime(opening_hours["close"], "%H:%M").time()
    if not opening <= pickup_time.time().replace(tzinfo=None) <= closing:
        raise HTTPException(status_code=400, detail="Choose a pickup time within opening hours")

    multipliers = settings_data["sizeMultipliers"]
    order_items = []
    subtotal = Decimal("0.00")

    for requested in payload.items:
        item = db.scalar(
            select(MenuItem)
            .options(selectinload(MenuItem.extras))
            .where(MenuItem.id == requested.menuItemId)
        )
        if item is None or not item.is_available:
            raise HTTPException(status_code=400, detail="A selected dish is unavailable")

        available_sizes = json.loads(item.available_sizes)
        if requested.size not in available_sizes:
            raise HTTPException(status_code=400, detail=f"{item.name} does not offer that size")

        extras_by_name = {extra.name: extra for extra in item.extras}
        if len(requested.extras) != len(set(requested.extras)):
            raise HTTPException(status_code=400, detail="An extra cannot be selected more than once")
        if any(name not in extras_by_name for name in requested.extras):
            raise HTTPException(status_code=400, detail=f"{item.name} does not offer one of those extras")

        base = Decimal(str(item.base_price)) * Decimal(str(multipliers[requested.size]))
        extras_total = sum(
            (Decimal(str(extras_by_name[name].price)) for name in requested.extras),
            Decimal("0"),
        )
        unit_price = _money(base + extras_total)
        subtotal += unit_price * requested.quantity
        order_items.append(
            OrderItem(
                menu_item_id=item.id,
                name=item.name,
                quantity=requested.quantity,
                size=requested.size,
                extras=json.dumps(requested.extras),
                price=float(unit_price),
            )
        )

    subtotal = _money(subtotal)
    order = Order(
        user_id=user.id,
        pickup_time=pickup_time.isoformat(),
        payment_method=payload.paymentMethod,
        subtotal=float(subtotal),
        total=float(subtotal),
        status="received",
        created_at=datetime.now(timezone.utc).isoformat(),
        items=order_items,
    )
    db.add(order)
    db.commit()
    return OrderOut.model_validate(_get_order(db, order.id))


@router.get("/orders", response_model=list[OrderOut])
def list_orders(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    statement = select(Order).options(selectinload(Order.items)).order_by(Order.id.desc())
    if user.role != "admin":
        statement = statement.where(Order.user_id == user.id)
    orders = db.scalars(statement).all()
    return [OrderOut.model_validate(order) for order in orders]


@router.get("/orders/{order_id}", response_model=OrderOut)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = _get_order(db, order_id)
    if user.role != "admin" and order.user_id != user.id:
        raise HTTPException(status_code=403, detail="You cannot view this order")
    return OrderOut.model_validate(order)


@router.patch("/orders/{order_id}/status", response_model=OrderOut)
def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = _get_order(db, order_id)
    if payload.status == "cancelled":
        if user.role != "admin" and order.user_id != user.id:
            raise HTTPException(status_code=403, detail="You cannot cancel this order")
        if order.status != "received":
            raise HTTPException(status_code=409, detail="Only received orders can be cancelled")
    else:
        if user.role != "admin":
            raise HTTPException(status_code=403, detail="Admin access required")
        allowed_next = {
            "received": "preparing",
            "preparing": "ready",
            "ready": "picked_up",
        }
        if allowed_next.get(order.status) != payload.status:
            raise HTTPException(status_code=409, detail="Invalid order status transition")

    order.status = payload.status
    db.commit()
    return OrderOut.model_validate(_get_order(db, order_id))
