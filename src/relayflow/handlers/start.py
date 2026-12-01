from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram_i18n import I18nContext

router = Router()

@router.message(CommandStart())
async def start(m: Message, i18n: I18nContext):
    firstname = m.from_user.first_name
    lastname = m.from_user.last_name if m.from_user.last_name else ""
    fullname = f"{firstname} {lastname}"
    
    await m.answer(i18n.get("welcome", name=fullname))