from sqlalchemy import create_engine
from pydantic_settings import BaseSettings, SettingsConfigDict
import asyncpg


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

settings = BDsettings
url = settings.database_url

print(url)
