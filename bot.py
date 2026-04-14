import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommandScopeAllPrivateChats
from dotenv import load_dotenv

from common.bot_cmds_list import private
from handlers.user_private import user_private_router

load_dotenv()

TOKEN = os.getenv("TOKEN")

dp = Dispatcher()

dp.include_router(user_private_router)


async def main():
    print("Бот запущен")
    if TOKEN is not None:
        bot = Bot(token=TOKEN)
    else:
        raise ValueError("Token can't be None")
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=private, scope=BotCommandScopeAllPrivateChats())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

