"""Application settings, read from environment variables."""

import os


class Config:
    """All Shubhant Store settings in one readable place."""

    APP_NAME = os.getenv("APP_NAME", "Shubhant Store")
    PORT = int(os.getenv("APP_PORT", "5000"))
    DATABASE_PATH = os.getenv("DATABASE_PATH", "database/shubhant-store.db")
