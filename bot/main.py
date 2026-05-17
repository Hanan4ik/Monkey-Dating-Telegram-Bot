"""
bot/main.py

MonkeyDate — pure text bot, no Mini App.

Flow:
  /start  →  welcome message + "Next monkey 🐒" button
  button  →  generate monkey (Mistral + wget), send photo + profile card
             then show the button again to keep swiping
"""

import asyncio
import logging
from os import getenv
from pathlib import Path

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    BufferedInputFile,
)
from form_generator.form_generator import next_form, fetch_monkey_photo

from dotenv import load_dotenv
load_dotenv()

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

NEXT_BUTTON = InlineKeyboardMarkup(inline_keyboard=[[
    InlineKeyboardButton(text="❤️", callback_data="next"),
    InlineKeyboardButton(text="💔", callback_data="next")
]])


def format_profile(data: dict) -> str:
    name = data.get("name", "Mystery Monkey")
    age  = data.get("age", "?")
    bio  = data.get("bio", "")
    return (
        f"<b>{name}</b>, {age}\n\n"
        f"{bio}"
    )

async def send_monkey(msg: Message):
    await msg.answer("Ищу бибизяну… 🍌")
 
    # Both the Mistral call and the httpx photo fetch happen here, off the event loop
    profile = await asyncio.to_thread(next_form)
    photo_bytes = fetch_monkey_photo()
 
    caption = format_profile(profile)
 
    if photo_bytes:
        await msg.answer_photo(
            photo=BufferedInputFile(photo_bytes, filename="monkey.jpg"),
            caption=caption,
            reply_markup=NEXT_BUTTON,
        )
    else:
        # Photo fetch failed — send text only
        await msg.answer(caption, reply_markup=NEXT_BUTTON)


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "🐵 <b>Привет, тут куча крутых бибизянок!</b>\n\n"
        "Нажимай, чтобы найти ту самую...",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[                                                                                                                                     
      InlineKeyboardButton(text="Вперёд 🚀", callback_data="next"),                                                                                                                 
 ]]))


@dp.callback_query(F.data == "next")
async def cb_next(callback: CallbackQuery):
    await callback.answer()  # dismiss the loading spinner on the button
    await send_monkey(callback.message)


async def main():
    await dp.start_polling(bot, skip_updates=True)


if __name__ == "__main__":
    asyncio.run(main())
