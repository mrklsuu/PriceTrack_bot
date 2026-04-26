from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import  DeclarativeBase
from config.generalsettings import Settings


settings = Settings()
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