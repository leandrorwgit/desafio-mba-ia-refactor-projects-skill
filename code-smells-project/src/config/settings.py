import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = os.getenv("DATABASE_PATH", str(BASE_DIR / "app.db"))
SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
TESTING = os.getenv("FLASK_TESTING", "false").lower() == "true"
