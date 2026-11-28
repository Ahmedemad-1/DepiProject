"""Public menu reads and admin-only menu management."""

import json

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, selectinload

from app.database import get_db
from app.deps import require_admin
from app.models import Category, MenuItem, MenuItemExtra, User
from app.schemas import MenuItemInput, MenuItemOut, MenuItemPatch


router = APIRouter(tags=["menu"])


def _load_item(db: Session, item_id: int) -> MenuItem:
    item = db.scalar(
        select(MenuItem)
        .options(selectinload(MenuItem.extras))
        .where(MenuItem.id == item_id)
    )
    if item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return item


def _set_values(item: MenuItem, values: dict, db: Session) -> None:
    field_map = {
        "name": "name",
        "nameAr": "name_ar",
        "description": "description",
        "descriptionAr": "description_ar",
        "basePrice": "base_price",
        "image": "image",
        "imageSquare": "image_square",
        "categoryId": "category_id",
        "availableSizes": "available_sizes",
        "isVegetarian": "is_vegetarian",
        "isAvailable": "is_available",
    }
    for api_name, value in values.items():
        if api_name in field_map:
            if value is None and api_name in {
                "name",
                "basePrice",
                "categoryId",
                "availableSizes",
                "isVegetarian",
                "isAvailable",
            }:
                raise HTTPException(status_code=422, detail=f"{api_name} cannot be empty")
            if api_name == "categoryId" and db.get(Category, value) is None:
                raise HTTPException(status_code=400, detail="Category does not exist")
            if api_name == "availableSizes":
                value = json.dumps(value, separators=(",", ":"))
            setattr(item, field_map[api_name], value)
    if "extras" in values:
        if values["extras"] is None:
            raise HTTPException(status_code=422, detail="extras cannot be null")
        item.extras.clear()
        item.extras.extend(
            MenuItemExtra(name=extra.name, name_ar=extra.nameAr, price=extra.price)
            for extra in values["extras"]
        )


@router.get("/menu", response_model=list[MenuItemOut])
def list_menu(
    category_id: int | None = Query(default=None, alias="categoryId"),
    is_vegetarian: bool | None = Query(default=None, alias="isVegetarian"),
    q: str | None = None,
    db: Session = Depends(get_db),
):
    statement = select(MenuItem).options(selectinload(MenuItem.extras))
    if category_id is not None:
        statement = statement.where(MenuItem.category_id == category_id)
    if is_vegetarian is not None:
        statement = statement.where(MenuItem.is_vegetarian == is_vegetarian)
    if q:
        search = f"%{q.strip()}%"
        statement = statement.where(
            or_(MenuItem.name.ilike(search), MenuItem.description.ilike(search))
        )
    items = db.scalars(statement.order_by(MenuItem.id)).all()
    return [MenuItemOut.model_validate(item) for item in items]


@router.get("/menu/{item_id}", response_model=MenuItemOut)
def get_menu_item(item_id: int, db: Session = Depends(get_db)):
    return MenuItemOut.model_validate(_load_item(db, item_id))


@router.post("/menu", response_model=MenuItemOut, status_code=status.HTTP_201_CREATED)
def create_menu_item(
    payload: MenuItemInput,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = MenuItem(available_sizes="[]")
    _set_values(item, payload.model_dump(), db)
    db.add(item)
    db.commit()
    return MenuItemOut.model_validate(_load_item(db, item.id))


@router.put("/menu/{item_id}", response_model=MenuItemOut)
def replace_menu_item(
    item_id: int,
    payload: MenuItemInput,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = _load_item(db, item_id)
    _set_values(item, payload.model_dump(), db)
    db.commit()
    return MenuItemOut.model_validate(_load_item(db, item_id))


@router.patch("/menu/{item_id}", response_model=MenuItemOut)
def update_menu_item(
    item_id: int,
    payload: MenuItemPatch,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = _load_item(db, item_id)
    _set_values(item, payload.model_dump(exclude_unset=True), db)
    db.commit()
    return MenuItemOut.model_validate(_load_item(db, item_id))


@router.delete("/menu/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_menu_item(
    item_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    item = _load_item(db, item_id)
    db.delete(item)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
