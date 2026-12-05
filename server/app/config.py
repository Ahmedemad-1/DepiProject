"""Application settings loaded from environment variables and server/.env."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    secret_key: str = "local-development-only-change-before-deploy"
    database_url: str = "sqlite:///./restaurant.db"
    cors_origins: list[str] = ["http://localhost:5173"]
    access_token_expire_minutes: int = 120

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
