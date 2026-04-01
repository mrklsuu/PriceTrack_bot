from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
def main_menu_kb():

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


def inline_kb(id_product):
    button = [InlineKeyboardButton(text='Удалить товар ❌', callback_data=f'delete_{id_product}')]
    keyboard = InlineKeyboardMarkup(inline_keyboard=[button])

    return keyboard

def products_inline_kb(page_products):
    button_list = []
    button_list.insert(0, InlineKeyboardButton(text="назад",
                                               callback_data=f'back_'))

    for i in range(len(page_products)):
        button_list.append(InlineKeyboardButton(text=page_products[i][0],
                                                callback_data=f'{page_products[i][0]}_{page_products[i][1]}'
                                                ))
    button_list.insert(len(button_list), InlineKeyboardButton(text="вперед",
                                                              callback_data=f'next_'))

    keyboard = InlineKeyboardMarkup(inline_keyboard=[button_list])
    return keyboard



remove_kb = ReplyKeyboardRemove()