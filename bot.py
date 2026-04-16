import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommandScopeAllPrivateChats

from common.bot_cmds_list import private_commands
from handlers.user_private import user_private_router
from config import config

dp = Dispatcher()

dp.include_router(user_private_router)

logger = logging.getLogger(__name__)


async def main():
    logging.basicConfig(level=logging.INFO)
    logger.info("Бот запущен!")
    bot = Bot(token=config.bot_token.get_secret_value())
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(
        commands=private_commands, scope=BotCommandScopeAllPrivateChats()
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
