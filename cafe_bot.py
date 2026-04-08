import asyncio
from aiogram import Bot,Dispatcher
import logging
from aiogram.filters import Command
from aiogram import types
from aiogram import F
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.types import CallbackQuery
from aiogram.types import BotCommand

logging.basicConfig(level=logging.DEBUG)

TOKEN = "ВАШ_ТОКЕН_ЗДЕСЬ"
bot = Bot(token=TOKEN)
dp = Dispatcher()

def start_main():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📋 Меню", callback_data="menu")],
            [InlineKeyboardButton(text="📍 Адрес", callback_data="address")],
            [InlineKeyboardButton(text= "📞 Контакты", callback_data="contact")]
        ]
    )
    return kb

def menu_cafe():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="☕ Кофе", callback_data="coffee")],
            [InlineKeyboardButton(text="🍔 Еда", callback_data="food")],
            [InlineKeyboardButton(text="🍰 Десерты", callback_data="desserts")],
            [InlineKeyboardButton(text="🧃 Напитки", callback_data="drinks")]
        ]
    )
    return kb

def menu_coffee():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Эспрессо — 500₸", callback_data="espresso")],
            [InlineKeyboardButton(text="Капучино — 700₸",callback_data="Cappuccino")],
            [InlineKeyboardButton(text="Латте — 800₸",callback_data="latte")],
            [InlineKeyboardButton(text="Американо — 600₸",callback_data="americano")]
        ]
    )
    return kb
def menu_food():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Бургер — 1500₸", callback_data="burger")],
            [InlineKeyboardButton(text="Сэндвич — 1200₸",callback_data="sandwich")],
            [InlineKeyboardButton(text="Паста — 1800₸",callback_data="pasta")],
            [InlineKeyboardButton(text="Салат — 1000₸",callback_data="salad")]
        ]
    )
    return kb

def menu_deserts():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Чизкейк — 900₸", callback_data="cheesecake")],
            [InlineKeyboardButton(text="Тирамису — 1000₸", callback_data="tiramisu")],
            [InlineKeyboardButton(text="Блины — 700₸", callback_data="pancakes")]
        ]
    )
    return kb

def menu_drinks():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Апельсиновый сок — 600₸", callback_data="orange_juice")],
            [InlineKeyboardButton(text="Лимонад — 500₸", callback_data="lemonade")],
            [InlineKeyboardButton(text="Вода — 300₸", callback_data="water")]
        ]
    )
    return kb
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Добро пожаловать в кафе Byte Cafe", reply_markup=start_main())


@dp.callback_query(F.data == "address")
async def contact(callback: types.CallbackQuery):
    await callback.message.answer("📍 Мы находимся:\nг. Алматы, ул. Примерная 1\nРаботаем: 8:00 - 22:00")
    await callback.answer()

@dp.callback_query(F.data == "contact")
async def address(callback: types.CallbackQuery):
    await callback.message.answer("📞 Контакты:\nТелефон: +7 700 000 0000\nTelegram: @byte_cafe")
    await callback.answer()

@dp.callback_query(F.data == "menu")
async def menu(callback: types.CallbackQuery):
    await callback.message.answer("Наш меню", reply_markup=menu_cafe())
    await callback.answer()


@dp.callback_query(F.data == "coffee")
async def coffee(callback: types.CallbackQuery):
    await callback.message.answer("☕ Кофе:", reply_markup=menu_coffee())
    await callback.answer()

@dp.callback_query(F.data == "food")
async def food(callback: types.CallbackQuery):
    await callback.message.answer("🍔 Еда:", reply_markup=menu_food())
    await callback.answer()

@dp.callback_query(F.data == "desserts")
async def desserts(callback: types.CallbackQuery):
    await callback.message.answer("🍰 Десерты:", reply_markup=menu_deserts())
    await callback.answer()

@dp.callback_query(F.data == "drinks")
async def drinks(callback: types.CallbackQuery):
    await callback.message.answer("🧃 Напитки:", reply_markup=menu_drinks())
    await callback.answer()

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")