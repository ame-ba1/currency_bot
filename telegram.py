import asyncio
import config
import aiogram
import logging
import json
import converter

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, KeyboardButton, KeyboardButtonRequestUser
from aiogram.types import ReplyKeyboardMarkup
from aiogram import F

bot = Bot(token=config.BOT_TOKEN)
dp = Dispatcher()

def open_rates(filename='rates.json'):
    with open(filename, 'r') as f:
        return json.load(f)

def get_currency(curr):
    rates = open_rates(filename='rates.json')
    rate = rates[curr]
    return rate

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="курс к Доллару")], [KeyboardButton(text="Настройки")]
    ],
    resize_keyboard=True
    )

currency_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Дирхам")], [KeyboardButton(text="Австралийский доллар")]
    ],
    resize_keyboard=True

    )

settings_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="изменить основную валюту")], [KeyboardButton(text="Админка")]
    ],
    resize_keyboard=True

)

admin_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="обновить бд")], [KeyboardButton(text="вернуться")]
    ],
    resize_keyboard=True
    )

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Добрый день!",
        reply_markup = main_kb
    )

@dp.message(F.text == "курс к Доллару")
async def currency(message: Message):
    await message.answer(
        "Выберите валюту",
        reply_markup = currency_kb

    )

@dp.message(F.text == "Дирхам")
async def aed_rate(message: Message):
    rate = get_currency('AED')
    await message.answer(
        f'курс Дирхама к Доллару = {rate}'
    )

@dp.message(F.text == "Австралийский доллар")
async def aed_rate(message: Message):
    rate = get_currency('AUD')
    await message.answer(
        f'курс Австралийского доллара к Доллару = {rate}'
    )

@dp.message(F.text == "Настройки")
async def settings(message: Message):
    await message.answer(
        'Добро пожаловать в настройки',
        reply_markup = settings_kb
    )

@dp.message(F.text == "Админка")
async def admin(message: Message):
    if message.from_user.id not in config.ADMINS:
        await message.answer(
            'отказано в доступе'
        )
    else:
        await message.answer(
            'добро пожаловать в админку',
            reply_markup = admin_kb
        )

@dp.message(F.text == 'обновить бд')
async def update_bd(message: Message):
    try:
        converter.currency_updater()
        await message.answer(
            'база данных успешно обновленна',
            reply_markup = settings_kb
        )
    except Exception:
        await message.answer(
            'произошла ошибка'
        )


@dp.message(F.text == "вернуться")
async def admin(message: Message):
    await message.answer(
        'Добрый день!',
        reply_markup = main_kb
    )

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("exit")
