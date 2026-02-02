"""
Reply keyboard builders.
Creates custom keyboards for bot users.
"""

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_keyboard() -> ReplyKeyboardMarkup:
    """
    Create main keyboard with quote button.
    
    Returns:
        ReplyKeyboardMarkup with "Цитата" button
    """
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Цитата")]
        ],
        resize_keyboard=True,  # Makes keyboard smaller
        one_time_keyboard=False  # Keyboard stays visible after button press
    )
    return keyboard
