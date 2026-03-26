"""
Application configuration loaded from environment variables.

Uses python-dotenv to load from .env file, with sensible defaults
for local development (SQLite database, mock Order API).

All settings are returned as an immutable NamedTuple — no mutation
after creation.
"""

import os
from typing import NamedTuple

from dotenv import load_dotenv

# Load .env file if present (no-op if missing)
load_dotenv()


class Settings(NamedTuple):
    """Immutable application settings."""

    # Database
    database_url: str = "sqlite:///smart_order_resolver.db"

    # Order Management API
    order_api_base_url: str = "http://localhost:5001"
    mock_order_api: bool = True

    # Application
    flask_env: str = "development"
    flask_debug: bool = True
    secret_key: str = "change-this-in-production"

    # Logging
    log_level: str = "INFO"

    # ML Model
    model_path: str = "ml/models/intent_classifier.joblib"

    # Confidence threshold for intent classification
    confidence_threshold: float = 0.6

    # Application version
    version: str = "1.0.0"


def get_settings() -> Settings:
    """
    Create a new Settings instance from environment variables.

    Returns a fresh immutable Settings object each call.
    Falls back to defaults for any unset variable.
    """
    return Settings(
        database_url=os.environ.get(
            "DATABASE_URL",
            Settings._field_defaults["database_url"],
        ),
        order_api_base_url=os.environ.get(
            "ORDER_API_BASE_URL",
            Settings._field_defaults["order_api_base_url"],
        ),
        mock_order_api=os.environ.get(
            "MOCK_ORDER_API", "true"
        ).lower() in ("true", "1", "yes"),
        flask_env=os.environ.get(
            "FLASK_ENV",
            Settings._field_defaults["flask_env"],
        ),
        flask_debug=os.environ.get(
            "FLASK_DEBUG", "1"
        ) == "1",
        secret_key=os.environ.get(
            "SECRET_KEY",
            Settings._field_defaults["secret_key"],
        ),
        log_level=os.environ.get(
            "LOG_LEVEL",
            Settings._field_defaults["log_level"],
        ),
        model_path=os.environ.get(
            "MODEL_PATH",
            Settings._field_defaults["model_path"],
        ),
        confidence_threshold=float(os.environ.get(
            "CONFIDENCE_THRESHOLD",
            str(Settings._field_defaults["confidence_threshold"]),
        )),
        version=Settings._field_defaults["version"],
    )
