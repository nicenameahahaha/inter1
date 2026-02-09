"""
Проверка подключения к БД (в т.ч. Railway) и наличия таблиц.
Запуск из папки бэкенда: python check_db.py
Использует DATABASE_URL из .env.
"""
import asyncio
import os
import sys

# Load .env before importing app modules
if os.path.isfile(".env"):
    from dotenv import load_dotenv
    load_dotenv()

from core.config import settings
from sqlalchemy import text
from db.session import engine
from db.session import Base
from models import User, Message, Integration  # noqa: F401 — регистрация в metadata


async def check():
    print("DATABASE_URL:", settings.DATABASE_URL[:50] + "..." if len(settings.DATABASE_URL) > 50 else settings.DATABASE_URL)
    try:
        async with engine.begin() as conn:
            # SQLite
            if "sqlite" in settings.DATABASE_URL:
                r = await conn.execute(text(
                    "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('users', 'messages', 'integration') ORDER BY name"
                ))
            else:
                # PostgreSQL
                r = await conn.execute(text(
                    "SELECT table_name FROM information_schema.tables "
                    "WHERE table_schema = 'public' AND table_name IN ('users', 'messages', 'integration') ORDER BY table_name"
                ))
            tables = [str(row[0]).lower() for row in r.fetchall()]
        print("Tables found:", tables)
        required = {"users", "messages", "integration"}
        if set(tables) >= required:
            print("OK: all required tables exist.")
        else:
            print("Missing:", required - set(tables), "- start app once: uvicorn main:app")
        return True
    except Exception as e:
        print("Error:", e)
        return False
    finally:
        await engine.dispose()


if __name__ == "__main__":
    ok = asyncio.run(check())
    sys.exit(0 if ok else 1)
