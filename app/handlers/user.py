"""
User handlers for regular bot interactions.
Handles /start command and quote button.
"""

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from app.database.requests import add_user
from app.keyboards.reply import get_main_keyboard
from app.utils.quotes import get_random_quote

# Create router for user handlers
router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    """
    Handle /start command.
    Registers user in database and shows welcome message with keyboard.
    """
    user_id = message.from_user.id
    username = message.from_user.username
    
    # Try to add user to database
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
    """
    Handle "Цитата" button press.
    Sends random motivational quote to user.
    """
    quote = get_random_quote()
    await message.answer(f"💡 {quote}")
