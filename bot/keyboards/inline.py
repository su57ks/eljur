from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from datetime import date, timedelta

def main_keyboard():
    builder = InlineKeyboardBuilder()
    builder.button(text="На завтра", callback_data="tomorrow")
    builder.button(text="Помощь", callback_data="help")
    builder.button(text="Профиль", callback_data="me")
    builder.button(text="На дату", callback_data="sel_date")
    builder.adjust(1) 
    keyboard = builder.as_markup()
    return keyboard

def to_main():
    builder = InlineKeyboardBuilder()
    builder.button(text="На главную", callback_data="main")
    keyboard = builder.as_markup()
    return keyboard

def select_date(date: date):
    builder = InlineKeyboardBuilder()
    for i in range(-2, 3):
        d = date + timedelta(days=i)
        builder.button(text=d.strftime("%d-%m-%Y"), callback_data="date_" + d.strftime("%d-%m-%Y"))
    builder.row(
        InlineKeyboardButton(text="Раньше", callback_data="past_" + date.strftime("%d-%m-%Y")),
        InlineKeyboardButton(text="Позже", callback_data="future_" + date.strftime("%d-%m-%Y")),
    )
    builder.button(text="На главную", callback_data="main")
    builder.adjust(1)
    keyboard = builder.as_markup()
    return keyboard

def to_dates():
    builder = InlineKeyboardBuilder()
    builder.button(text="На главную", callback_data="main")
    builder.button(text="К датам", callback_data="sel_date")
    builder.adjust(1)
    keyboard = builder.as_markup()
    return keyboard