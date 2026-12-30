from decimal import Decimal
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables / .env."""

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Smart-Bundle Analytics API"
    app_env: str = "development"
    log_level: str = "INFO"

    database_url: str = "sqlite:///./smart_bundling_dev.db"
    auth_mode: str = "dev_header"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    max_uplift_rate: Decimal = Decimal("10.0")
    model_artifacts_dir: str = "ml_artifacts"
    dead_stock_min_history_days: int = 30

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
