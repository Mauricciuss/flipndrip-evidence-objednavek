from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FlipnDrip Evidence Objednavek"
    environment: str = "development"
    database_url: str = "sqlite+pysqlite:///./data/flipndrip.sqlite3"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
