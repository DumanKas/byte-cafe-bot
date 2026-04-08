import asyncio
from aiogram import Bot, Dispatcher,types
import logging
from aiogram.types import Message, BotCommand
from aiogram.filters import Command
from aiogram import F
import random
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.types import CallbackQuery
from database import create_database, add_user
logging.basicConfig(level=logging.INFO)
TOKEN = "8672694577:AAGu03kpq0zvjBCDZpD1jRy7JwU5UXqYiuQ"

bot = Bot(token=TOKEN)
dp = Dispatcher()
message_count = 0
@dp.message(Command('start'))
async def start(message: Message):
    add_user(
        user_id=message.from_user.id,
        name=message.from_user.first_name,
        username=message.from_user.username
    )
    await message.answer("Привет я твой первый бот")

@dp.message(Command('menu'))
async def menu(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Случайное число"), KeyboardButton(text="Помощь")],
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите пункт меню",reply_markup=kb)

@dp.message(Command('id'))
async def id_def(message: Message):
    kb1 = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Мой ID")],
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите пункт меню", reply_markup=kb1)


@dp.message(Command('help'))
async def help_def(message: Message):
    help_text = (
        "<b>Доступные команды:</b>\n"
        "/start - Запустить бота\n"
        "/help - Список команд\n"
        "/random - Случайное число"
    )
    await message.answer(help_text, parse_mode="HTML")



@dp.message(Command('random'))
async def random_def(message: Message):
    a = random.randint(1,100)
    await message.answer(str(a))

@dp.message(Command('inline'))
async def inline_def(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Нажми", callback_data="btn1")],
            [InlineKeyboardButton(text='Второй', callback_data="btn2")]
        ]
    )
    await message.answer("Это инлайн", reply_markup=kb)

@dp.message(Command('about'))
async def about_def(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text = "Об авторе", callback_data="button1")],
             [InlineKeyboardButton(text= "О боте", callback_data="button2")],
        ]
    )
    await message.answer("Информация", reply_markup=kb)



@dp.message(F.text == "Случайное число")
async def btn_def(message: Message):
    a = random.randint(1,100)
    await message.answer(str(a))
@dp.message(F.text == "Помощь")
async def btn_help(message: Message):
    await message.answer("Я бот который умеет:\n/random - случайное число\n/menu - меню")
@dp.message(F.text == "Мой ID")
async def btn_id(message: Message):
    user_id =message.from_user.id
    await message.answer(f"Твой личный id {user_id}")
@dp.message(F.photo)
async def photo(message: Message):
    await message.answer("Ого, крутое фото")

@dp.message(F.sticker)
async def sticker(message: Message):
    await message.answer("Прикольный стикер")
@dp.callback_query(F.data == "btn1")
async def btn1(callback: CallbackQuery):
    await callback.message.answer("Ты нажал первую кнопку")
    await callback.answer()
@dp.callback_query(F.data == "btn2")
async def callback_btn2(callback: CallbackQuery):
    await callback.message.answer("Ты нажал вторую кнопку!")
    await callback.answer()

@dp.callback_query(F.data == "button1")
async def button1(callback: CallbackQuery):
    await callback.message.answer("Меня зовут Думан, будущий backend разраб")
    await callback.answer()

@dp.callback_query(F.data == "button2")
async def button2(callback: CallbackQuery):
    await callback.message.answer("Я первый бот Думана 🤖")
    await callback.answer()
@dp.message(F.text)
async def text(message: Message):
    global message_count
    message_count += 1
    msg_text = message.text.lower()

    if "плохо" in msg_text:
        await message.answer("Не грусти, всё будет хорошо!")
    elif "привет" in message.text:
        await message.answer("И тебе привет, юзер!")
    else:
        await message.answer(f'Ты написал {msg_text}')

    await message.answer(f"Это сообщение №{message_count} с момента запуска бота!")


async def main():
    create_database()

    await bot.set_my_commands([
        BotCommand(command="start", description="Запуск"),
        BotCommand(command="help", description="Помощь"),
        BotCommand(command="random", description="Рандом"),
        BotCommand(command="inline", description="Инлайн кнопка"),
        BotCommand(command="menu", description="Меню"),
        BotCommand(command="id", description="Мой ID"),
        BotCommand(command="about", description="Информация обо мне и боте")

    ])
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")