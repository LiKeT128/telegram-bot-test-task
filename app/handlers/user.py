from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from app.database.requests import add_user
from app.keyboards.reply import get_main_keyboard
from app.utils.quotes import get_random_quote

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    user_id = message.from_user.id
    username = message.from_user.username
    
    is_new = await add_user(user_id, username)
    
    if is_new:
        welcome_text = (
            f"👋 Привет, {message.from_user.first_name}!\n\n"
            "✅ Ты успешно зарегистрирован в системе.\n\n"
            "Нажми на кнопку ниже, чтобы получить случайную мотивационную цитату! 💪"
        )
    else:
        welcome_text = (
            f"👋 С возвращением, {message.from_user.first_name}!\n\n"
            "Ты уже зарегистрирован. Жми на кнопку, чтобы получить цитату! 💪"
        )
    
    await message.answer(
        welcome_text,
        reply_markup=get_main_keyboard()
    )


@router.message(F.text == "Цитата")
async def send_quote(message: Message):
    quote = get_random_quote()
    await message.answer(f"💡 {quote}")
