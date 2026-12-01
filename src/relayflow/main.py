import asyncio
from pathlib import Path
from relayflow.config import settings

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import User

from aiogram_i18n import I18nMiddleware
from aiogram_i18n.cores import FluentRuntimeCore
from aiogram_i18n.managers import BaseManager

from relayflow.handlers import start

BASE_DIR = Path(__file__).resolve().parent


class UserManager(BaseManager):
    async def get_locale(self, event_from_user: User | None = None) -> str:
        if event_from_user and event_from_user.language_code:
            return event_from_user.language_code.split("-")[0]
        return self.default_locale

    async def set_locale(self, locale: str, event_from_user: User | None = None) -> None:
        pass



async def start_bot() -> None:
    bot = Bot(
        token=settings.telegram_bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()

    dp.include_router(start.router)

    i18nMiddleware = I18nMiddleware(
        core=FluentRuntimeCore(path=BASE_DIR / "locales/{locale}"),
        default_locale="en",
        manager=UserManager(),
    )
    i18nMiddleware.setup(dp)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

def main() -> None:
    asyncio.run(start_bot())

if __name__ == "__main__":
    main()