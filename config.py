import os
from datetime import timedelta

CONFIG = {
    "SQLALCHEMY_DATABASE_URI": os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://postgres:postgres@localhost:5432/taskdb"
    ),
    "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    "SECRET_KEY": os.getenv("SECRET_KEY", "dev-secret-change-me"),
    "JWT_ACCESS_TOKEN_EXPIRES": timedelta(hours=1),
    "DEBUG": os.getenv("FLASK_ENV") == "development",
}