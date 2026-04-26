from sqlalchemy import text, insert, select, exists, func, delete

from database.connectiondb import engine, session
from database.models import Base, Users, Products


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

        except:
            await sess.rollback()
            raise
        finally:
            await sess.close()


async def insert_product(user_id: str, product: str, url: str, new_price: float):
    product_pos = Products(user_id=user_id, product=product,url=url, new_price=new_price, last_price=54254)
    async with session() as sess:
        try:
            sess.add(product_pos)
            await sess.commit()

        except:
            await sess.rollback()
            raise
        finally:
            await sess.close()


async def is_user(user_id: str):
    async with session() as sess:

        exists_user = await sess.execute(select(Users).where(Users.user_id == user_id))
        has_data = exists_user.scalar_one_or_none()

        return has_data is not None



async def take_products(user_id_: str, page: int):
    list_of_products = []

    async with session() as sess:
        stmt = select(Products).order_by(Products.id)
        result = await sess.execute(stmt)
        positions = result.scalars().all()
        if len(positions) != 0:
            for product in positions:
                if product.user_id == user_id_:
                    if product.product:
                        product_name = product.product
                    else:
                        product_name = "Без названия"
                    list_of_products.append([product_name, product.id])
            start = page * 3
            end = start + 3
            return list_of_products[start:end]

        return None


async def take_product_info(id_):
    async with session() as sess:
        stmt = select(Products).order_by(Products.id)
        result = await sess.execute(stmt)
        positions = result.scalars().all()
        if len(positions) != 0:
            for i in range(len(positions)):
                if str(positions[i].id) == id_:
                    await sess.close()
                    return positions[i].url, positions[i].new_price

        await sess.close()
        return None


async def delete_products(id_):
    async with session() as sess:
        try:
            stmt = delete(Products).where(Products.id == int(id_))
            await sess.execute(stmt)
            await sess.commit()
        except:
            await sess.rollback()
            raise
        finally:
            await sess.close()
