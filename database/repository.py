from sqlalchemy import text, insert, select
from .connectiondb import engine, session
from .models import Base, Users, Products


async def connection_async():
    async with engine.connect() as conn:
        result = await conn.execute(text('SELECT VERSION()'))
        print(f"{result.all()=}")


async def create_tables():
    async with engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)



async def insert_to_users_table(userid: str):
    async with session() as sess:
        try:
            sess.add(Users(user_id=userid))
            await sess.commit()

        except Exception as exep:
            await sess.rollback()
            raise exep
        finally:
            sess.close()

async def insert_product(flag):
    product_pos = Products(user_id="Misha", product="Iphone 4s", new_price=423424, last_price=54254)
    async with session() as sess:
        try:
            sess.add(product_pos)
            await sess.commit()

        except Exception as exep:
            await sess.rollback()
            raise exep
        finally:
            sess.close()