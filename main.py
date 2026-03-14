import asyncio
from database.repository import create_tables, insert_to_users_table, insert_product


async def main():
    await create_tables()
    await insert_to_users_table()
    await insert_product()


asyncio.run(main())