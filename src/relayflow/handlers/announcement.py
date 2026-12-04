from relayflow.config import settings

from aiogram import Router
from aiogram.types import Message
from aiogram_i18n import I18nContext

router = Router()

@router.message()
async def announcement(m: Message, i18n: I18nContext):
    await m.answer(i18n.get("announcement_answer"))
    await m.copy_to(chat_id=settings.telegram_channel)