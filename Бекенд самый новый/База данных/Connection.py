import asyncpg
from argon2 import PasswordHasher
import asyncio

ph = PasswordHasher()


async def register_user(username, password, email):
    conn = await asyncpg.connect('postgresql://postgres:bWxwEtCVffrEnGOwKgertZtLesXuXVbb@tramway.proxy.rlwy.net:15565/railway')

    # Хэшируем пароль
    password_hash = ph.hash(password)

    await conn.execute("""
        INSERT INTO users (username, password, email) 
        VALUES ($1, $2, $3)
    """, username, password_hash, email)

    await conn.close()
