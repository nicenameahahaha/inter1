import os
from dotenv import load_dotenv

load_dotenv()

def _normalize_database_url(url: str) -> str:
    """Railway и другие сервисы часто отдают postgresql://; для async нужен postgresql+asyncpg://."""
    if not url:
        return url
    if url.startswith("postgresql://") and "+asyncpg" not in url:
        return url.replace("postgresql://", "postgresql+asyncpg://", 1)
    return url


class Settings:
    def __init__(self):
        self.TG_BOT_TOKEN: str = os.getenv("TG_BOT_TOKEN", "")
        # Публичный URL бэкенда (нужен для регистрации webhook Telegram). Пример: https://your-app.railway.app
        self.BASE_URL: str = os.getenv("BASE_URL", "").rstrip("/")
        raw_db = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./messenger.db")
        self.DATABASE_URL: str = _normalize_database_url(raw_db)
        self.DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
        # CORS: разрешённые источники для фронтенда (через запятую) или "*" для всех
        self.CORS_ORIGINS: str = os.getenv("CORS_ORIGINS", "*")

        if not self.DATABASE_URL:
            raise ValueError("DATABASE_URL must be set")

settings = Settings()