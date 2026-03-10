import asyncio
from database.repository import create_tables, insert_tables


async def main():
    await create_tables()
    await insert_tables()


asyncio.run(main())