"""
Admin handlers for administrative commands.
Works only in designated admin chat.
"""

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

from app.config import ADMIN_CHAT_ID
from app.database.requests import get_user_count, get_all_user_ids

# Create router for admin handlers
router = Router()


@router.message(Command("stat"), F.chat.id == ADMIN_CHAT_ID)
async def cmd_stat(message: Message):
    """
    Handle /stat command in admin chat.
    Shows total number of registered users.
    """
    count = await get_user_count()
    await message.answer(
        f"📊 <b>Статистика бота</b>\n\n"
        f"👥 Зарегистрировано пользователей: <b>{count}</b>",
        parse_mode="HTML"
    )


@router.message(Command("newsletter"), F.chat.id == ADMIN_CHAT_ID)
async def cmd_newsletter(message: Message):
    """
    Handle /newsletter command in admin chat.
    Broadcasts message to all registered users.
    
    Usage: /newsletter <text>
    """
    # Extract text after command
    text = message.text.replace("/newsletter", "", 1).strip()
    
    if not text:
        await message.answer(
            "❌ Ошибка: укажите текст рассылки.\n\n"
            "Использование: /newsletter <текст>"
        )
        return
    
    # Get all user IDs from database
    user_ids = await get_all_user_ids()
    
    if not user_ids:
        await message.answer("❌ В базе данных пока нет пользователей.")
        return
    
    # Send newsletter to all users
    success_count = 0
    failed_count = 0
    
    for user_id in user_ids:
        try:
            await message.bot.send_message(user_id, text)
            success_count += 1
        except Exception as e:
            # User might have blocked the bot or deleted their account
            failed_count += 1
            print(f"⚠️ Failed to send to {user_id}: {e}")
    
    # Report results to admin
    await message.answer(
        f"✅ <b>Рассылка завершена</b>\n\n"
        f"📬 Отправлено: <b>{success_count}</b>\n"
        f"❌ Не удалось отправить: <b>{failed_count}</b>",
        parse_mode="HTML"
    )
