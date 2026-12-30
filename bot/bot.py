from bot.handlers.user import urouter
from bot.handlers.admin import arouter
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
import asyncio
from cache.scheduler import update_loop, daily_digest
from parser import Parser

async def run_bot(parser: Parser):
    bot = Bot(BOT_TOKEN)
    bot.parser = parser
    dp = Dispatcher()

    dp.include_router(urouter)
    dp.include_router(arouter)

    asyncio.create_task(update_loop(parser))
    asyncio.create_task(daily_digest(bot))
    
    await dp.start_polling(bot)