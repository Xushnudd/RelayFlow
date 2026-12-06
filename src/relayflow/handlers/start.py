from aiogram import Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from aiogram_i18n import I18nContext, LazyFilter

router = Router()

@router.message(CommandStart())
@router.message(LazyFilter("main_menu"))
async def start(m: Message, i18n: I18nContext) -> None:
    """
    This handler receives messages with `/start` command
    """
    firstname = m.from_user.first_name
    lastname = m.from_user.last_name or ""
    fullname = f"{firstname} {lastname}".strip()

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=i18n.get("btn_send_post"))],
            [KeyboardButton(text=i18n.get("btn_change_lang"))]
        ],
        resize_keyboard=True
    )
    
    await m.answer(i18n.get("welcome", name=fullname), reply_markup=kb)