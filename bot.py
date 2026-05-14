import asyncio
import os
import random
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, \
    CallbackQuery
from aiogram.filters import Command

# Отримання токену з перемінних оточення (обов'язково для Railway)
TOKEN = os.getenv("8476618316:AAGY-CNnsHxneE0SfuzLw21WphTmktiyJS0")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- КЛАВІАТУРИ ---

# Головне меню (Reply-клавіатура)
menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Цікавий факт 💡")],
        [KeyboardButton(text="Мій розклад 📅"), KeyboardButton(text="Налаштування ⚙️")]
    ],
    resize_keyboard=True
)

# Вікторина (Inline-клавіатура)
quiz_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="1991 рік", callback_query_data="quiz_correct")],
        [InlineKeyboardButton(text="1996 рік", callback_query_data="quiz_wrong")],
        [InlineKeyboardButton(text="2004 рік", callback_query_data="quiz_wrong")]
    ]
)


# --- ХЕНДЛЕРИ КОМАНД ---

@dp.message(Command("start"))
async def cmd_start(message: Message):
    user_name = message.from_user.first_name
    await message.answer(
        f"Привіт, {user_name}! 👋 Ласкаво просимо до нашого бота. Оберіть дію в меню нижче 👇",
        reply_markup=menu_keyboard
    )


@dp.message(Command("help"))
async def cmd_help(message: Message):
    help_text = (
        "Доступні команди бота:\n"
        "/start — Перезапустити бота та відкрити меню\n"
        "/help — Список можливостей бота\n"
        "/about — Інформація про розробника\n"
        "/menu — Відкрити головне меню\n"
        "/quiz — Запустити інтерактивну вікторину"
    )
    await message.answer(help_text)


@dp.message(Command("about", "version"))
async def cmd_about(message: Message):
    await message.answer("Розробник цього бота: [Ваше Ім'я або Нікнейм] 👨‍💻\nВерсія: 1.0.0")


@dp.message(Command("menu"))
async def cmd_menu(message: Message):
    await message.answer("Ось ваше інтерактивне меню 👇", reply_markup=menu_keyboard)


@dp.message(Command("quiz"))
async def cmd_quiz(message: Message):
    await message.answer(
        "Питання вікторини: В якому році Україна проголосила незалежність? 🇺🇦",
        reply_markup=quiz_keyboard
    )


# --- ХЕНДЛЕРИ ІНЛАЙН КНОПОК (ВІКТОРИНА) ---

@dp.callback_query(F.data.startswith("quiz_"))
async def handle_quiz_answer(callback: CallbackQuery):
    if callback.data == "quiz_correct":
        await callback.answer("Правильно! ✅", show_alert=True)
        await callback.message.edit_text(
            "Питання: В якому році Україна проголосила незалежність?\n\nВаша відповідь: 1991 рік. **Правильно! ✅**")
    else:
        await callback.answer("Спробуй ще раз! ❌", show_alert=True)


# --- РОЗУМНІ ВІДПОВІДІ НА ТЕКСТ ---

@dp.message(F.text)
async def handle_text(message: Message):
    text = message.text.lower().strip()
    user_name = message.from_user.first_name

    # Відповіді на звичайні повідомлення
    if "привіт" in text:
        await message.answer(f"І тобі привіт, {user_name}! 😊 Радий спілкуванню. Чим можу допомогти?")
        return

    if "дякую" in text:
        await message.answer("Будь ласка! Звертайся, якщо знадобиться допомога. 😉")
        return

    if "історія" in text:
        history_events = [
            "14 травня 1948 року — проголошено незалежність Держави Ізраїль.",
            "24 серпня 1991 року — Верховна Рада України прийняла Акт проголошення незалежності України.",
            "20 липня 1969 року — американський космічний корабель «Аполлон-11» здійснив посадку на Місяць."
        ]
        await message.answer(f"📜 Випадкова подія з історії:\n{random.choice(history_events)}")
        return

    # Відповіді на кнопки Reply-клавіатури
    if message.text == "Цікавий факт 💡":
        facts = [
            "Мед ніколи не псується. Його знаходили в давньоєгипетських гробницях, і він досі їстівний.",
            "Восьминоги мають три серця та блакитну кров.",
            "Банани є ягодами, а полуниця — ні."
        ]
        await message.answer(f"💡 Цікавий факт:\n{random.choice(facts)}")

    elif message.text == "Мій розклад 📅":
        await message.answer("📅 Ваш розклад порожній. Для налаштування розкладу зверніться до адміністратора.")

    elif message.text == "Налаштування ⚙️":
        await message.answer("⚙️ Меню налаштувань: Мова (UA), Сповіщення (Ввімкнено).")

    else:
        await message.answer("Я не впевнений, що зрозумів вас. Скористайтеся меню або командою /help.")


# --- ЗАПУСК БОТА ---

async def main():
    print("Бот успішно запущений!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())