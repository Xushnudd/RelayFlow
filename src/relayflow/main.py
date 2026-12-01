import asyncio
from relayflow.config import settings
from aiogram import Bot, Dispatcher

from relayflow.handlers import start

async def start_bot() -> None:
    bot = Bot(token=settings.telegram_bot_token)
    dp = Dispatcher()

    dp.include_router(start.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

def main() -> None:
    asyncio.run(start_bot())

if __name__ == "__main__":
    main()