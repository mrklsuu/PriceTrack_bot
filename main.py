import asyncio
from database.repository import create_tables
from bot.connectionbot import dp, bot_url

async def main():
    await create_tables()
    await dp.start_polling(bot_url)

asyncio.run(main())
