import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from tokrill import to_qril
from getword import getwords

API_TOKEN = "8329396433:AAE2abrS9RvWF1IpnlmV2MlD60E5XtpHLTc"

# Bot va Dispatcher obyektlarini yaratamiz
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# /start va /help komandasi uchun handler
@dp.message(Command("start", "help"))
async def send_welcome(message: Message):
    await message.answer("Hi!\nI'm EchoBot!\nPowered by aiogram 3.")

# Oddiy echo handler
@dp.message()
async def echo_message(message: Message):
    if not message.text:
        return
    for matn in message.text.split():
        word = to_qril(matn)
        print(message.text.split())
        result = getwords(word)
        if result['available']:
            response = f'✅{word.capitalize()}\n'
        else:
            response = f'❌{word.capitalize()}\n'
        await message.answer(response)


# Asosiy ishga tushirish funksiyasi
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())