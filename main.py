# main.py
import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv

# Завантажуємо дані з .env
load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Кнопка для замовлення
def get_main_keyboard():
    kb = ReplyKeyboardBuilder()
    kb.button(text="🛒 Зробити замовлення")
    return kb.as_markup(resize_keyboard=True)

# Команда /start
@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        "Привіт! Я бот для прийому замовлень. Натисни кнопку нижче 👇",
        reply_markup=get_main_keyboard()
    )

# Обробка натискання кнопки
@dp.message(lambda message: message.text == "🛒 Зробити замовлення")
async def make_order(message: types.Message):
    await message.answer("Напиши, будь ласка, що саме ти хочеш замовити ✍️")
    dp.message.register(process_order)  # наступне повідомлення буде як замовлення

# Приймаємо текст замовлення
async def process_order(message: types.Message):
    order_text = message.text
    await message.answer("✅ Дякую! Твоє замовлення прийняте.")
    
    # Відправляємо сповіщення адміну
    await bot.send_message(
        ADMIN_ID,
        f"📦 Нове замовлення від @{message.from_user.username or 'користувача'}:\n\n{order_text}"
    )

async def main():
    print("Бот запущений ✅")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
