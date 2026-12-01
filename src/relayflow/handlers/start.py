from aiogram import Router, types
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start(m: types.Message):
    await m.answer("Hello from RelayFlow")