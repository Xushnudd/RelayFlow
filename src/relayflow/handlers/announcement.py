from aiogram import Router, Bot, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram_i18n import I18nContext, LazyFilter

from relayflow.config import settings
from relayflow.utils.is_subscribed import is_subscribed

router = Router()

class PostState(StatesGroup):
    waiting_for_post = State()

    

@router.message(LazyFilter("btn_send_post"))
async def start_announcement(m: Message, state: FSMContext, i18n: I18nContext) -> None:
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=i18n.get("main_menu"))]
        ],
        resize_keyboard=True
    )
    await state.set_state(PostState.waiting_for_post)
    await m.answer(i18n.get("announcement_send_post"), reply_markup=kb)



@router.message(
        StateFilter(PostState.waiting_for_post),
        ~LazyFilter("main_menu"),
        ~CommandStart()
)
async def announcement(m: Message, state: FSMContext, bot: Bot, i18n: I18nContext) -> None:
    if not await is_subscribed(bot=bot, user_id=m.from_user.id):
        kb = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text=i18n.get("btn_follow"), url=f"https://t.me/{settings.telegram_channel}")],
                [InlineKeyboardButton(text=i18n.get("btn_check"), callback_data=f"check_sub:{m.message_id}")]
            ]
        )
        await m.answer(i18n.get("caption_follow_check"), reply_markup=kb)
    else:
        await m.copy_to(chat_id=f"@{settings.telegram_channel}")
        await m.answer(i18n.get("announcement_answer"))
    await state.clear()



@router.callback_query(F.data.startswith("check_sub:"))
async def check_subscribed(c: CallbackQuery, bot: Bot, i18n: I18nContext) -> None:
    if not await is_subscribed(bot=bot, user_id=c.from_user.id):
        await c.answer(i18n.get("caption_follow_check"), show_alert=True)
    else:
        await c.message.delete()
        await bot.copy_message(
            chat_id=f"@{settings.telegram_channel}",
            from_chat_id=int(c.from_user.id),
            message_id=int(c.data.split(":")[1])
        )
        await bot.send_message(
            chat_id=int(c.from_user.id),
            text=i18n.get("announcement_answer")
        )
        await c.answer()