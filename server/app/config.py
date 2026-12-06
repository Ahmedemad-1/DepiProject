"""Application settings loaded from environment variables and server/.env."""

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    secret_key: str = Field(min_length=32)
    database_url: str = "sqlite:///./restaurant.db"
    cors_origins: list[str] = ["http://localhost:5173"]
    access_token_expire_minutes: int = 120

    @field_validator("secret_key")
    @classmethod
    def reject_placeholder_secret(cls, value: str) -> str:
        if value.lower().startswith("change-me"):
            raise ValueError("Set SECRET_KEY to a private random value before starting the API")
        return value

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
