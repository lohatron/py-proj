from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart
import asyncio
from defaault import cars_btn
import os
import dotenv
import random

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    s1 = random.randrange(1,7)
    s2 = random.randrange(1,7)
    s3 = random.randrange(1,7)
    await message.answer(
f'''
{s1},{s2},{s3}
''')
    if s1 == s2 ==s3:
        await message.answer("siz yutdingiz")
    else:
        await message.answer("siz yutqizdingiz")
    


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())