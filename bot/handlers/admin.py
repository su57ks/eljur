from aiogram import Router
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
from cache.scheduler import refresh_week
import asyncio
from config import GROUP_CHAT_ID
from datetime import date, timedelta
from cache.json_cache import get_date_data

arouter = Router()

@arouter.message(Command("update"))
async def update(message: Message):
    await message.answer("Запуск принудительного обновления кэша")
    parser = message.bot.parser
    print("start parsing")
    await asyncio.to_thread(refresh_week, parser)
    await message.answer("Принудительное обновление кэша завершено")

@arouter.message(Command("post"))
async def post(message: Message):
    tomorrow = date.today() + timedelta(days=1)
    formatted_date = tomorrow.strftime("%d-%m-%Y")
    s = f"Расписание и дз на {formatted_date}"
    for lesson in get_date_data(formatted_date)["objects"]:
        s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"]}\n"
    await message.bot.send_message(
        chat_id=GROUP_CHAT_ID,
        text=s
    )

@arouter.message(Command("log"))
async def log(message: Message):
    await message.answer("скоро")

@arouter.message(Command("cache"))
async def cache(message: Message):
    file = FSInputFile("data/cache.json")
    await message.answer_document(file, caption="Актуальный кэш")

@arouter.message(Command("admin"))
async def admin(message: Message):
    await message.answer("Список команд админа:\n/update - принудительное обновление кэша\n/post - принудительная публикация\n/log - получение файла логов\n/cache - получение файла кэша")