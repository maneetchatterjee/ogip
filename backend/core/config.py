from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    project_name: str = "Open Global Intelligence Platform"
    api_v1_prefix: str = "/api/v1"
    log_level: str = "INFO"

    relational_database_url: str = "postgresql+psycopg://ogip:ogip@localhost:5432/ogip"
    timeseries_database_url: str = "postgresql+psycopg://ogip:ogip@localhost:5433/ogip_timeseries"
    redis_url: str = "redis://localhost:6379/0"


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""

    return Settings()
