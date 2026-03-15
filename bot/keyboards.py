from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
def main_menu_keyboard():

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📦 Мои товары")],
            [KeyboardButton(text="➕ Добавить товар")],
            [KeyboardButton(text="ℹ️ Помощь")]
        ],
        resize_keyboard=True,
        input_field_placeholder=None
    )

    return keyboard


def in_line_buttons():
    button = [
        InlineKeyboardButton(text='Удалить товар ❌', callback_data='delete_')
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=[button])

    return keyboard

