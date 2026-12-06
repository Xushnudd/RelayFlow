import asyncpg

async def create_pool(dsn: str) -> asyncpg.Pool:
    return await asyncpg.create_pool(dsn=dsn, min_size=2, max_size=10)

async def init_db(pool: asyncpg.Pool) -> None:
    async with pool.acquire() as conn:
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                telegram_id BIGINT UNIQUE NOT NULL,
                lang VARCHAR(5) NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)