import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, BotCommand, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, \
    InlineKeyboardButton

API = "8413891248:AAF2-xkvubR3nl8arCsCkC5cz1hc8f5c5s4"

router=Router()

async def defoult(bot:Bot):
    commad=[
        BotCommand(command='start',description="Boshla"),
        BotCommand(command='help',description="Yordam")
    ]
    await bot.set_my_commands(commad)

menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Bos Meni",url="https://t.me/+998997212017")]

    ])


dp = Dispatcher()
@dp.message(Command('start'))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom, {html.bold(message.from_user.full_name)}!",reply_markup=menu)



@dp.message()
async def echo_handler(message: Message) -> None:
    await message.answer(f"{message.text}")


async def main() -> None:
    bot = Bot(token=API, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await defoult(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
