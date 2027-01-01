from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
from cache.scheduler import refresh_week
import asyncio
from config import GROUP_CHAT_ID, ADMINS, CACHE_FILE_PATH, LOG_FILE_PATH
from datetime import date, timedelta
from cache.json_cache import get_date_data, save_date_data
import logging
from changes.utils import get_change, update_change

logger = logging.getLogger(__name__)

arouter = Router()

async def check_rights(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer("Неизвестная команда")
        logging.warning(f"No rights message {message.text} from {message.from_user.id}")
        return False
    return True

@arouter.message(Command("update"))
async def update(message: Message):
    r = await check_rights(message)
    if r:
        await message.answer("Запуск принудительного обновления кэша")
        logging.info(f"Start force update by request from {message.from_user.id}")
        parser = message.bot.parser
        await asyncio.to_thread(refresh_week, parser)
        await message.answer("Принудительное обновление кэша завершено")
        logging.info("Force update successful")

@arouter.message(Command("post"))
async def post(message: Message):
    r = await check_rights(message)
    if r:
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
    r = await check_rights(message)
    if r:
        file = FSInputFile(LOG_FILE_PATH)
        await message.answer_document(file, caption="Актуальный лог")

@arouter.message(Command("cache"))
async def cache(message: Message):
    r = await check_rights(message)
    if r:
        file = FSInputFile(CACHE_FILE_PATH)
        await message.answer_document(file, caption="Актуальный кэш")

@arouter.message(Command("admin"))
async def admin(message: Message):
    r = await check_rights(message)
    if r:
        await message.answer("Список команд админа:\n/update - принудительное обновление кэша\n/post - принудительная публикация\n/log - получение файла логов\n/cache - получение файла кэша")

@arouter.message(Command("check"))
async def check(message: Message):
    r = await check_rights(message)
    if r:
        id = int(message.text.split(" ")[1])
        verdict = message.text.split(" ")[2]
        change = get_change(id)
        if change["checked"]:
            await message.answer(f"Уже проверено {change["checked_by"]}. Вердикт: {change["verdict"]}")
            return
        if verdict == "s":
            dat = change["date"]
            num = change["lesson_num"]
            day = get_date_data(dat)
            day["objects"][num - 1]["homework"] = change["text"]
            await message.bot.send_message(
                chat_id=change["from"],
                text=f"Ваш запрос ID {id} одобрен админом {message.from_user.id}"
            )
            save_date_data(dat, day)
        elif verdict == "a":
            dat = change["date"]
            num = change["lesson_num"]
            day = get_date_data(dat)
            day["objects"][num - 1]["homework"] += change["text"]
            await message.bot.send_message(
                chat_id=change["from"],
                text=f"Ваш запрос ID {id} одобрен админом {message.from_user.id}"
            )
            save_date_data(dat, day)
        elif verdict == "c":
            await message.bot.send_message(
                chat_id=change["from"],
                text=f"Ваш запрос ID {id} отклонен админом {message.from_user.id}"
            )
        change["checked"] = True
        change["checked_by"] = message.from_user.id
        change["verdict"] = verdict
        update_change(change, change["id"] - 1)

@arouter.message(F.text.startswith("/"))
async def all(message: Message):
    await message.answer("Неизвестная команда")