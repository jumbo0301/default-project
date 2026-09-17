"""Application configuration loaded from environment variables / .env."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent


@dataclass(frozen=True)
class Settings:
    """Runtime settings populated from the environment."""

    app_name: str
    app_env: str
    app_debug: bool
    log_level: str
    host: str
    port: int
    secret_key: str

    @classmethod
    def from_env(cls) -> Settings:
        load_dotenv(BASE_DIR / ".env")

        def _as_bool(value: str | None, default: bool = False) -> bool:
            if value is None:
                return default
            return value.strip().lower() in {"1", "true", "yes", "on"}

        return cls(
            app_name=os.getenv("APP_NAME", "default-project"),
            app_env=os.getenv("APP_ENV", "development"),
            app_debug=_as_bool(os.getenv("APP_DEBUG"), True),
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            host=os.getenv("HOST", "127.0.0.1"),
            port=int(os.getenv("PORT", "8000")),
            secret_key=os.getenv("SECRET_KEY", ""),
        )


settings = Settings.from_env()
