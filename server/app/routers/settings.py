"""Public restaurant settings stored in the application database."""

import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.default_settings import DEFAULT_SETTINGS
from app.deps import get_current_user
from app.models import RestaurantSettings, User
from app.schemas import SettingsOut


router = APIRouter(tags=["settings"])


def ensure_default_settings(db: Session) -> None:
    if db.get(RestaurantSettings, 1) is None:
        db.add(
            RestaurantSettings(
                id=1,
                data=json.dumps(DEFAULT_SETTINGS, separators=(",", ":")),
            )
        )
        db.commit()


def load_settings(db: Session) -> dict:
    try:
        row = db.get(RestaurantSettings, 1)
        if row is None:
            raise HTTPException(status_code=503, detail="Restaurant settings are not initialized")
        return json.loads(row.data)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Stored restaurant settings are invalid") from None


@router.get("/settings", response_model=SettingsOut)
def get_settings(db: Session = Depends(get_db)):
    return load_settings(db)


@router.put("/settings", response_model=SettingsOut)
def update_settings(
    payload: SettingsOut,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    row = db.get(RestaurantSettings, 1)
    if row is None:
        row = RestaurantSettings(id=1, data="{}")
        db.add(row)
    row.data = payload.model_dump_json(by_alias=True)
    db.commit()
    return payload
