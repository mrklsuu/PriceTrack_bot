from sqlalchemy.ext.asyncio import create_async_engine
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import text
import asyncio


class BDsettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='../.env/')
    DB_USER: str
    DB_PASS: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    @property
    def database_url(self):
        #postgresqltasyncpg://arseniisheidin:@localhost:5432/TelegramBot
        return f'postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}'


settings = BDsettings()
url = settings.database_url

engine = create_async_engine(
        url,
        echo=False,
        # pool_size=5,
        # max_overflow=10
    )

async def connection_async():
    async with engine.connect() as conn:
        result = await conn.execute(text('SELECT VERSION()'))
        print(f"{result.all()=}")


asyncio.run(connection_async())


