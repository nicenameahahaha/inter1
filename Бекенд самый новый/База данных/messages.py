import asyncpg


async def send_message(sender_id, receiver_username, message_text):
    conn = await asyncpg.connect('postgresql://postgres:bWxwEtCVffrEnGOwKgertZtLesXuXVbb@tramway.proxy.rlwy.net:15565/railway')

    # Получаем ID получателя
    receiver_id = await conn.fetchval("""
        SELECT id FROM users WHERE username = $1
    """, receiver_username)

    if receiver_id:
        await conn.execute("""
            INSERT INTO messages (sender_id, receiver_id, message)
            VALUES ($1, $2, $3)
        """, sender_id, receiver_id, message_text)

    await conn.close()
