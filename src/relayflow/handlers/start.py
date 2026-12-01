from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram_i18n import I18nContext

router = Router()

async def start(m: Message, i18n: I18nContext) -> None:
    firstname = m.from_user.first_name
    lastname = m.from_user.last_name or ""
    fullname = f"{firstname} {lastname}".strip()
    
    await m.answer(i18n.get("welcome", name=fullname))

router.message.register(start, CommandStart())