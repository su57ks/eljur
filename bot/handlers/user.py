from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from cache.json_cache import get_date_data
from datetime import date, timedelta, datetime
from parser.utils import validate
from changes.utils import add_change, get_new_id
from time import time
from config import ADMINS
from bot.keyboards.inline import to_main, main_keyboard, select_date, to_dates

urouter = Router()

@urouter.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет! Бот находтся в активной разработке!", reply_markup=main_keyboard())

@urouter.callback_query(F.data == "main")
async def main(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text("Привет! Бот находтся в активной разработке!", reply_markup=main_keyboard())

@urouter.message(Command("commands"))
async def cmd(message: Message):
    await message.answer("Доступные команды: \n/commands - список команд\n/help - помощь\n/suggest - скоро\n/me - скоро\n/tomorrow - расписание и дз на завтра\n/date <дата> - расписание и дз на произвольную дату в формате ДД-ММ-ГГГГ")

@urouter.callback_query(F.data == "help")
async def help(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text("Вопросы/баги/предложения - @su57ks или https://github.com/su57ks/eljur/issues", reply_markup=to_main())

@urouter.message(Command("suggest")) # /suggest <date> <num> <text>
async def suggest(message: Message):
    dat = message.text.split(" ", 3)[1]
    num = message.text.split(" ", 3)[2]
    text = message.text.split(" ", 3)[3]
    cid = get_new_id()
    add_change({
        "time": int(time()),
        "from": message.from_user.id,
        "date": dat,
        "lesson_num": int(num),
        "text": text,
        "checked": False,
        "id": cid
    })
    for id in ADMINS:
        await message.bot.send_message(
                    chat_id=id,
                    text=f"Запрос на изменение от {message.from_user.id} на {dat} урок номер {num}: {text}.\nID запроса: {cid}\n\nИспользуйте\n/check {cid} a/c/s"
                )

@urouter.callback_query(F.data == "me")
async def me(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text("скоро", reply_markup=to_main())

@urouter.callback_query(F.data == "tomorrow")
async def me(callback: CallbackQuery):
    await callback.answer()
    tomorrow = date.today() + timedelta(days=1)
    formatted_date = tomorrow.strftime("%d-%m-%Y")
    s = f"Расписание и дз на {formatted_date}\n"
    data = get_date_data(formatted_date)
    if data["objects"] == []:
        await callback.message.edit_text(f"Данных на дату {formatted_date} нет", reply_markup=to_main())
        return
    for lesson in data["objects"]:
        s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"] if lesson["homework"] else "-"}\n"
    await callback.message.edit_text(s, reply_markup=to_main())
    return

@urouter.callback_query(F.data == "sel_date")
async def me(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text("Выберите дату:", reply_markup=select_date(date.today()))

@urouter.callback_query(F.data.startswith("past_"))
async def past(callback: CallbackQuery):
    await callback.answer()
    d = datetime.strptime(callback.data.replace("past_", ""), "%d-%m-%Y").date()
    await callback.message.edit_text("Выберите дату:", reply_markup=select_date(d - timedelta(days=5)))

@urouter.callback_query(F.data.startswith("future_"))
async def future(callback: CallbackQuery):
    await callback.answer()
    d = datetime.strptime(callback.data.replace("future_", ""), "%d-%m-%Y").date()
    await callback.message.edit_text("Выберите дату:", reply_markup=select_date(d + timedelta(days=5)))

@urouter.callback_query(F.data.startswith("date_"))
async def d(callback: CallbackQuery):
    await callback.answer()
    formatted_date = datetime.strptime(callback.data.replace("date_", ""), "%d-%m-%Y").date()
    s = f"Расписание и дз на {formatted_date}\n"
    data = get_date_data(formatted_date.strftime("%d-%m-%Y"))
    if data["objects"] == []:
        await callback.message.edit_text(f"Данных на дату {formatted_date} нет", reply_markup=to_dates())
        return
    for lesson in data["objects"]:
        s += f"{lesson["lesson_number"]}. {lesson["subject"]}. {lesson["time"]} ДЗ: {lesson["homework"] if lesson["homework"] else "-"}\n"
    await callback.message.edit_text(s, reply_markup=to_dates())
    return