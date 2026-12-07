import asyncpg
from aiogram import Router
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram_i18n import I18nContext, LazyFilter

from relayflow.db.users import add_user

router = Router()

@router.message(CommandStart())
@router.message(LazyFilter("main_menu"))
async def start(
    m: Message | CallbackQuery,
    pool: asyncpg.Pool, 
    i18n: I18nContext,
    state: FSMContext,
) -> None:
    """
    This handler receives messages with `/start` command
    """
    if not m.from_user:
        return

    user_id = m.from_user.id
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

    await add_user(pool=pool, telegram_id=user_id)

    message = m.message if isinstance(m, CallbackQuery) else m
    if message:
        await message.answer(i18n.get("welcome", name=fullname), reply_markup=kb)
    await state.clear()
