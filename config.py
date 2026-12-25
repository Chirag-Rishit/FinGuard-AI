
import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv

# Project root: D:\FinGuard-AI
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables from project root
load_dotenv(BASE_DIR / ".env")

# PostgreSQL configuration
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("FINGUARD_DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "finguard_db")

if not DB_PASSWORD:
    raise ValueError("FINGUARD_DB_PASSWORD is not configured.")

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:"
    f"{quote_plus(DB_PASSWORD)}@{DB_HOST}:"
    f"{DB_PORT}/{DB_NAME}"
)

# JWT configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not JWT_SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY is not configured.")

JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
)
