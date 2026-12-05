from relayflow.config import settings

from aiogram import Router, Bot
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram_i18n import I18nContext

from relayflow.utils.is_subscribed import is_subscribed

router = Router()

@router.message()
async def announcement(m: Message, bot: Bot, i18n: I18nContext):
    if not await is_subscribed(bot=bot, user_id=m.from_user.id):
        kb = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=i18n.get("btn_follow"), url=f"https://t.me/{settings.telegram_channel}")],
                [InlineKeyboardButton(text=i18n.get("btn_check"), callback_data="check_sub")]
            ]
        )
        await m.answer(i18n.get("caption_follow_check"), reply_markup=kb)
    else:
        await m.answer(i18n.get("announcement_answer"))
        await m.copy_to(chat_id=f"@{settings.telegram_channel}")