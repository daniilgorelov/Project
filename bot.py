import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup
from dotenv import load_dotenv

load_dotenv()

BTN_EVENTS = "Мероприятия"
BTN_MY_REGS = "Мои записи"
BTN_HELP = "Помощь"

dp = Dispatcher()


def main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_EVENTS), KeyboardButton(text=BTN_MY_REGS)],
            [KeyboardButton(text=BTN_HELP)],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие в меню",
    )


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(
        f"Привет, {name}! 👋\n\n"
        "Я бот для записи на мероприятия. Здесь вы сможете смотреть "
        "список событий и управлять своими записями.\n\n"
        "Выберите раздел в меню ниже.",
        reply_markup=main_menu(),
    )


@dp.message(Command("help"))
@dp.message(F.text == BTN_HELP)
async def handle_help(message: Message) -> None:
    await message.answer(
        "ℹ️ Помощь\n\n"
        "• «Мероприятия» — список доступных событий\n"
        "• «Мои записи» — ваши записи\n"
        "• /start — вернуться в главное меню\n\n"
        "(Раздел в разработке.)",
        reply_markup=main_menu(),
    )


@dp.message(F.text == BTN_EVENTS)
async def handle_events(message: Message) -> None:
    await message.answer(
        "📅 Список мероприятий скоро появится. Раздел в разработке.",
        reply_markup=main_menu(),
    )


@dp.message(F.text == BTN_MY_REGS)
async def handle_my_registrations(message: Message) -> None:
    await message.answer(
        "🗂 Ваши записи скоро будут здесь. Раздел в разработке.",
        reply_markup=main_menu(),
    )


@dp.message()
async def handle_unknown(message: Message) -> None:
    # Любой другой текст/стикер/фото и т.д. — просто подсказка, без падения.
    await message.answer(
        "Не понимаю это сообщение 🤔\n"
        "Выберите кнопку в меню или отправьте /start.",
        reply_markup=main_menu(),
    )


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit(
            "Переменная окружения BOT_TOKEN не задана. "
            "Создайте файл .env по образцу .env.example."
        )

    bot = Bot(token=token)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
