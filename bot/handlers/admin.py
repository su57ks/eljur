from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from cache.scheduler import refresh_week

arouter = Router()

@arouter.message(Command("update"))
async def update(message: Message):
    await message.answer("скоро")

@arouter.message(Command("post"))
async def post(message: Message):
    await message.answer("скоро")

@arouter.message(Command("log"))
async def log(message: Message):
    await message.answer("скоро")

@arouter.message(Command("cache"))
async def cache(message: Message):
    await message.answer("скоро")

@arouter.message(Command("admin"))
async def admin(message: Message):
    await message.answer("скоро")