import asyncpg

async def add_user(pool: asyncpg.Pool, telegram_id: int) -> None:
    async with pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO users (telegram_id) VALUES ($1)
            ON CONFLICT (telegram_id) DO NOTHING;
            """,
            telegram_id
        )

async def get_user_lang(pool: asyncpg.Pool, telegram_id: int) -> str | None:
    async with pool.acquire() as conn:
        return await conn.fetchval(
            "SELECT lang FROM users WHERE telegram_id = $1;",
            telegram_id
        )

async def set_user_lang(pool: asyncpg.Pool, telegram_id: int, lang: str) -> None:
    async with pool.acquire() as conn:
        await conn.execute(
            "UPDATE users SET lang = $1 WHERE telegram_id = $2;",
            lang, telegram_id
        )