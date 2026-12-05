from relayflow.config import settings

from aiogram import Bot
from aiogram.enums import ChatMemberStatus
from aiogram.exceptions import TelegramBadRequest

VALID_STATUSES = {
    ChatMemberStatus.MEMBER,
    ChatMemberStatus.ADMINISTRATOR,
    ChatMemberStatus.CREATOR,
}

async def is_subscribed(bot: Bot, user_id: int, channel: str = settings.telegram_channel) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=f"@{channel}", user_id=user_id)
        if member.status not in VALID_STATUSES:
            return False
    except TelegramBadRequest:
        return False
    return True