"""Public settings endpoint backed by the project's mock data source."""

import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.schemas import SettingsOut


router = APIRouter(tags=["settings"])
MOCK_DB_PATH = Path(__file__).resolve().parents[2] / "mock" / "db.json"


def load_settings() -> dict:
    try:
        with MOCK_DB_PATH.open(encoding="utf-8") as mock_file:
            data = json.load(mock_file)
    except (OSError, json.JSONDecodeError):
        raise HTTPException(status_code=500, detail="Settings data could not be loaded") from None
    return data["settings"]


@router.get("/settings", response_model=SettingsOut)
def get_settings():
    return load_settings()
