from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from cache.json_cache import get_date_data
from datetime import date, timedelta
from parser.utils import validate

urouter = Router()

@urouter.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет! Бот находтся в активной разработке! Используй /commands или меню что бы узнать о доступных командах.")

@urouter.message(Command("commands"))
async def cmd(message: Message):
    await message.answer("Доступные команды: \n/commands - список команд\n/help - помощь\n/suggest - скоро\n/me - скоро\n/tomorrow - расписание и дз на завтра\n/date <дата> - расписание и дз на произвольную дату в формате ДД-ММ-ГГГГ")

@urouter.message(Command("help"))
async def help(message: Message):
    await message.answer("Вопросы/баги/предложения - @su57ks или https://github.com/su57ks/eljur/issues")

@urouter.message(Command("suggest"))
async def suggest(message: Message):
    await message.answer("скоро")

@urouter.message(Command("me"))
async def me(message: Message):
    await message.answer("скоро")

@urouter.message(Command("tomorrow"))
async def me(message: Message):
    tomorrow = date.today() + timedelta(days=1)
    formatted_date = tomorrow.strftime("%d-%m-%Y")
    s = f"Расписание и дз на {formatted_date}\n"
    data = get_date_data(formatted_date)
    if data["objects"] == []:
        await message.answer(f"Данных на дату {formatted_date} нет")
        return
    for lesson in data["objects"]:
        s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"] if lesson["homework"] else "-"}\n"
    await message.answer(s)
    return

@urouter.message(Command("date"))
async def d(message: Message):
    formatted_date = message.text.split(" ")[1]
    r = validate(formatted_date)
    if r:
        s = f"Расписание и дз на {formatted_date}\n"
        data = get_date_data(formatted_date)
        if data["objects"] == []:
            await message.answer(f"Данных на дату {formatted_date} нет")
            return
        for lesson in data["objects"]:
            s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"] if lesson["homework"] else "-"}\n"
        await message.answer(s)
        return
    await message.answer("Пожалуйста используйте формат ДД-ММ-ГГГГ")