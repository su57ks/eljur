from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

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