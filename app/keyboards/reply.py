from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_keyboard() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Цитата")]
        ],
        resize_keyboard=True,
        one_time_keyboard=False
    )
    return keyboard
