from aiogram import Router, types, F
from bot.keyboards import main_menu_keyboard, in_line_buttons
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from database.repository import insert_to_users_table, is_user, insert_product

class AddProduct(StatesGroup):
    waiting_product = State()

router = Router()


@router.message(CommandStart())
async def command_start_handler(message: types.Message):
    await message.answer(f"Приветствую! {message.from_user.full_name} \n\n"
                         f"\nЯ телеграм бот который будет отслеживать цены на ваши любимые товары!"
                         f" Что бы продолжить нажмите на кнопку добавить товар и вставьте ссылку",
                         reply_markup=main_menu_keyboard()
                         )


@router.message(F.text == "➕ Добавить товар")
async def add_product_handler(message: types.Message, state: FSMContext):
    user_id = message.from_user.username
    if not await is_user(user_id):
        await insert_to_users_table(userid=user_id)
    await message.answer("Отправь ссылку на товар")
    await state.set_state(AddProduct.waiting_product)


@router.message(AddProduct.waiting_product)
async def save_product(message: types.Message, state: FSMContext):
    user_id = message.from_user.username
    url = message.text
    if url.startswith("http://") or url.startswith("https://"):
        await insert_product(user_id=user_id, product='lol',url=url)
        await message.answer("✅ Товар добавлен", reply_markup=main_menu_keyboard())
        await state.clear()
    else:
        await message.answer('❌ неправильная ссылка, отправь еще раз!')