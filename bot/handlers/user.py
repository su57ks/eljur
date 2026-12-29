from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from cache.json_cache import get_date_data

urouter = Router()

@urouter.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет! Бот находтся в активной разработке! Исаользуй /commands или меню что бы узнать о доступных командах.")

@urouter.message(Command("commands"))
async def cmd(message: Message):
    await message.answer("Доступные команды: /commands - список команд /help - помощь /suggest - скоро /me - скоро")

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
    s = ""
    for lesson in get_date_data("29-12-2026")["objects"]:
        s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"]}\n"
    await message.answer(s)