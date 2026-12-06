import asyncio, asyncpg
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import User

from aiogram_i18n import I18nMiddleware
from aiogram_i18n.cores import FluentRuntimeCore
from aiogram_i18n.managers import BaseManager

from relayflow.config import settings
from relayflow.db.connection import create_pool, init_db
from relayflow.db.users import get_user_lang, set_user_lang

from relayflow.handlers import start, announcement, select_language

BASE_DIR = Path(__file__).resolve().parent


class UserManager(BaseManager):
    async def get_locale(self, event_from_user: User | None = None, pool: asyncpg.Pool | None = None) -> str:
        if event_from_user:
            if pool:
                db_lang = await get_user_lang(pool=pool, telegram_id=event_from_user.id)
                if db_lang:
                    return db_lang
                
            if event_from_user.language_code:
                return event_from_user.language_code.split("-")[0]

        return self.default_locale

    async def set_locale(self, locale: str, event_from_user: User | None = None, pool: asyncpg.Pool | None = None) -> None:
        if event_from_user and pool:
            await set_user_lang(pool=pool, telegram_id=event_from_user.id, lang=locale)



bot = Bot(token=settings.telegram_bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

i18nMiddleware = I18nMiddleware(
    core=FluentRuntimeCore(path=BASE_DIR / "locales/{locale}"),
    default_locale="en",
    manager=UserManager(),
)
i18nMiddleware.setup(dp)

dp.include_router(start.router)
dp.include_router(announcement.router)
dp.include_router(select_language.router)

async def start_bot() -> None:
    pool = await create_pool(settings.database_url)
    await init_db(pool=pool)

    dp["pool"] = pool

    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        await pool.close()
        await bot.session.close()

def main() -> None:
    asyncio.run(start_bot())

if __name__ == "__main__":
    main()