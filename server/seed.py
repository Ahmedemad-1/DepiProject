"""Idempotently load the project's mock data into the SQLite database."""

import json
from pathlib import Path

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import Base, SessionLocal, engine
from app.models import (
    Category,
    MenuItem,
    MenuItemExtra,
    Order,
    OrderItem,
    Reservation,
    User,
)
from app.security import hash_password


MOCK_DB_PATH = Path(__file__).resolve().parent / "mock" / "db.json"


def _record(db: Session, model, record_id: int):
    item = db.get(model, record_id)
    if item is None:
        item = model(id=record_id)
        db.add(item)
    return item


def seed_data(db: Session) -> None:
    with MOCK_DB_PATH.open(encoding="utf-8") as mock_file:
        data = json.load(mock_file)

    for row in data["categories"]:
        category = _record(db, Category, row["id"])
        category.name = row["name"]
        category.name_ar = row.get("nameAr")
        category.description = row.get("description")
        category.image = row.get("image")

    for row in data["menuItems"]:
        item = _record(db, MenuItem, row["id"])
        item.category_id = row["categoryId"]
        item.name = row["name"]
        item.name_ar = row.get("nameAr")
        item.description = row.get("description")
        item.description_ar = row.get("descriptionAr")
        item.base_price = row["basePrice"]
        item.image = row.get("image")
        item.image_square = row.get("imageSquare")
        item.available_sizes = json.dumps(
            row.get("availableSizes", ["small", "medium", "large"]), separators=(",", ":")
        )
        item.is_vegetarian = row.get("isVegetarian", False)
        item.is_available = row.get("isAvailable", True)
        item.extras = [
            MenuItemExtra(name=extra["name"], name_ar=extra.get("nameAr"), price=extra["price"])
            for extra in row.get("extras", [])
        ]

    for row in data["users"]:
        user = _record(db, User, row["id"])
        user.name = row["name"]
        user.email = row["email"].lower()
        user.password_hash = hash_password(row["password"])
        user.phone = row.get("phone")
        user.role = row["role"]

    for row in data["orders"]:
        order = _record(db, Order, row["id"])
        order.user_id = row["userId"]
        order.pickup_time = row["pickupTime"]
        order.payment_method = row["paymentMethod"]
        order.subtotal = row["subtotal"]
        order.total = row["total"]
        order.status = row["status"]
        order.created_at = row["createdAt"]

    for row in data["orderItems"]:
        order_item = _record(db, OrderItem, row["id"])
        order_item.order_id = row["orderId"]
        order_item.menu_item_id = row.get("menuItemId")
        order_item.name = row["name"]
        order_item.quantity = row["quantity"]
        order_item.size = row.get("size", "medium")
        order_item.extras = json.dumps(row.get("extras", []))
        order_item.price = row["price"]

    for row in data["reservations"]:
        reservation = _record(db, Reservation, row["id"])
        reservation.user_id = row["userId"]
        reservation.date = row["date"]
        reservation.time = row["time"]
        reservation.party_size = row["partySize"]
        reservation.phone = row.get("phone")
        reservation.note = row.get("note")
        reservation.status = row["status"]

    db.commit()


def main() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_data(db)
        counts = {
            model.__tablename__: db.scalar(select(func.count()).select_from(model))
            for model in (Category, MenuItem, User, Order, OrderItem, Reservation)
        }
    print("Seed complete:", counts)


if __name__ == "__main__":
    main()
