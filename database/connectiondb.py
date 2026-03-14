from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import  DeclarativeBase
from pydantic_settings import BaseSettings, SettingsConfigDict


class BDsettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env')
    DB_USER: str
    DB_PASS: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    @property
    def database_url(self):
        return f'postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}'


settings = BDsettings()
url = settings.database_url

engine = create_async_engine(
        url,
        echo=True,
        # pool_size=5,
        # max_overflow=10
    )

session = async_sessionmaker(engine)

class Base(DeclarativeBase):
    pass