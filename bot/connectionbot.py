from config.generalsettings import Settings
from aiogram import Bot, Dispatcher
from bot.handlers import router

settings = Settings()
bot_url = Bot(token=settings.BOT_TOKEN)


dp = Dispatcher()
dp.include_router(router)