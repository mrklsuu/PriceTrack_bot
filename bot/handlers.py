from aiogram import Router, types, F

from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from parser.parser_factory import ParserFactory
from bot.keyboards import main_menu_kb, inline_kb, remove_kb, products_inline_kb
from database.repository import insert_to_users_table, is_user, insert_product, take_products, take_product_info, delete_products

class Survey(StatesGroup):
    waiting_product = State()
    select_product = State()
    deleting_product = State()

router = Router()

async def is_registered(message: types.Message):
    user_id = message.from_user.username
    if not await is_user(user_id):
        await insert_to_users_table(userid=user_id)


@router.message(CommandStart())
async def command_start_handler(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(f"Приветствую! {message.from_user.full_name} \n\n"
                         f"\nЯ телеграм бот который будет отслеживать цены на ваши любимые товары!"
                         f" Что бы продолжить нажмите на кнопку добавить товар и вставьте ссылку",
                         reply_markup=main_menu_kb()
                         )


@router.message(F.text == "➕ Добавить товар")
async def buttons_handler(message: types.Message, state: FSMContext):
    await is_registered(message)
    await message.answer("Отправь ссылку на товар", reply_markup=remove_kb)
    await state.set_state(Survey.waiting_product)


@router.message(Survey.waiting_product)
async def save_product_handler(message: types.Message, state: FSMContext):
    user_id = message.from_user.username
    url = message.text or message.caption

    await is_registered(message)

    if url.startswith("http://") or url.startswith("https://"):
        factory = ParserFactory(url)
        parser = factory.create_parser()
        if parser is None:
            await message.answer("К сожалению данный сайт не поддерживается", reply_markup=main_menu_kb())
        else:
            await parser.run()
            await insert_product(user_id=user_id, product=parser.get_name(), url=url, new_price=parser.get_price())
            await message.answer("✅ Товар добавлен", reply_markup=main_menu_kb())
            await state.clear()
    else:
        await message.answer("❌ неправильная ссылка или формат ссылки, отправь еще раз!")



@router.message(F.text == "📦 Мои товары")
async def all_products_handler(message: types.Message, state: FSMContext):
    await is_registered(message)
    page = 0
    products = await take_products(message.from_user.username, page)
    if products:
        await message.answer(text=f'страница: {page+1}\n{' '.join(i[0] for i in products)}',
                             reply_markup=products_inline_kb(products))

        await state.set_state(Survey.select_product)
    else:
        await message.answer(text="❌ У тебя еще нету товаров!")


@router.callback_query(Survey.deleting_product)
async def product_handler(callback: types.CallbackQuery, state: FSMContext):
        id_data = await state.get_data()
        await delete_products(id_data['id_user'][1])
        await callback.message.answer('товар удален ✅',
                                         reply_markup=main_menu_kb())
        await state.clear()


@router.callback_query(Survey.select_product)
async def product_handler(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    page = data.get("page", 0)
    title_id = callback.data.split('_')
    if title_id[0] != "delete":
        if callback.data == "next_":
            page += 1
        elif callback.data == "back_":
            page -= 1
        else:
                product_values = await take_product_info(title_id[1])
                print(product_values)
                await callback.message.edit_text(
                                                    f"Название: {title_id[0]}     |    "
                                                     f"Цена сейчас: {product_values[1]}\n"
                                                     f"Ссылка:{product_values[0]}",
                                                     reply_markup=inline_kb(title_id[1])
                                                 )

                await callback.answer()
                return

        products = await take_products(callback.from_user.username, page)
        pretty_names = f"страница: {page+1} \n{' '.join([p[0] for p in products])}"

        if not products:
            await callback.answer("Больше товаров нет")
            return

        await state.update_data(page=page, products=products)

        await callback.message.edit_text(
            pretty_names,
            reply_markup=products_inline_kb(products)
        )
    else:
        await state.update_data(id_user=title_id)
        await state.set_state(Survey.deleting_product)

@router.message(F.text == "ℹ️ Помощь")
async def info_help(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(text="обратная свзяь при возникших трудностях с \nиспользованием/багами/предложениями: "
                              "arseniiworksh@gmail.com \n"
                              "или вы можете связаться с нами просто написав текст ниже:")