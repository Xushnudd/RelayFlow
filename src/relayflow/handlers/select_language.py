import asyncpg
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram_i18n import I18nContext, LazyFilter

from relayflow.handlers.start import start

router = Router()

@router.message(LazyFilter("btn_change_lang"))
async def select_language(
    m: Message,
    i18n: I18nContext,
) -> None:
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=i18n.get("select_language_btn_uz"), callback_data="uz")],
            [InlineKeyboardButton(text=i18n.get("select_language_btn_ru"), callback_data="ru")],
            [InlineKeyboardButton(text=i18n.get("select_language_btn_en"), callback_data="en")]
        ]
    )

    await m.answer(i18n.get("select_language_text"), reply_markup=kb)

@router.callback_query(F.data.in_({"uz", "ru", "en"}))
async def check_lang(
    c: CallbackQuery,
    pool: asyncpg.Pool,
    i18n: I18nContext,
    state: FSMContext
) -> None:
    await i18n.set_locale(c.data)
    await c.answer()
    await c.message.delete()
    await start(c.message, pool=pool, i18n=i18n, state=state)