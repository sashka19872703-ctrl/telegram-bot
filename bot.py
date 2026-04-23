import asyncio

from aiogram import Bot, Dispatcher, types, F, Router
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

print("БОТ СТАРТАНУЛСЯ ✔")

TOKEN = "7718718855:AAHc4mGeB-gBdx04BCCdcTvndgfAkoYSNhw"

bot = Bot(token=TOKEN)
dp = Dispatcher()

router = Router()
dp.include_router(router)

# --- ЛИЧКА ---
@dp.message()
async def on_comment(message: types.Message):

    # работаем только с группой обсуждений
    if message.chat.type not in ("group", "supergroup"):
        return

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Чат", url="https://t.me/ymoonni")],
        [InlineKeyboardButton(text="Сотрудничество", url="https://t.me/ssllvks")],
        [InlineKeyboardButton(text="TikTok", url="https://www.tiktok.com/@moonnkkaa")]
    ])

    await bot.send_photo(
        chat_id=message.chat.id,
        photo="AgACAgIAAyEFAASv9aM7AAO8aepdwiKgOjKO4uA2MTYe6kB2CQcAAqISaxvzrVlLfaw2CP10wZUBAAMCAAN5AAM7BA",
        reply_to_message_id=message.message_id,
        reply_markup=keyboard
    )
  
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())