import asyncio
from sqlalchemy import text, insert
from .connectiondb import engine
from .models import metadata_obj, users_table


async def connection_async():
    async with engine.connect() as conn:
        result = await conn.execute(text('SELECT VERSION()'))
        print(f"{result.all()=}")



async def create_tables():
    async with engine.connect() as conn:
        await conn.run_sync(metadata_obj.drop_all)
        await conn.run_sync(metadata_obj.create_all)


async def insert_tables():
    async with engine.connect() as conn:
        stmt = insert(users_table).values(
            [
                {"telegram_id": "Bobr"},
                {"telegram_id": "kurv"}
            ]
        )
        await conn.execute(stmt)
        await conn.commit()
