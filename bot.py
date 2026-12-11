import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
ADMIN_ID_RAW = os.getenv("ADMIN_ID", "").strip()
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://t.me/kimoproduct").strip()

if not BOT_TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN в Railway Variables.")
if not ADMIN_ID_RAW.isdigit():
    raise RuntimeError("Не задан корректный ADMIN_ID в Railway Variables.")
ADMIN_ID = int(ADMIN_ID_RAW)

logging.basicConfig(level=logging.INFO)
bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=MemoryStorage())


class OrderForm(StatesGroup):
    service = State()
    details = State()
    contact = State()


def menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🧩 Услуги", callback_data="services"),
         InlineKeyboardButton(text="💰 Цены", callback_data="prices")],
        [InlineKeyboardButton(text="🖼 Портфолио", callback_data="portfolio"),
         InlineKeyboardButton(text="📝 Оставить заявку", callback_data="order")],
        [InlineKeyboardButton(text="📢 Наш канал", url=CHANNEL_URL)],
    ])


def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📝 Оставить заявку", callback_data="order")],
        [InlineKeyboardButton(text="🏠 Главное меню", callback_data="home")],
    ])


SERVICES = {
    "sites": "<b>🌐 Сайты</b>\\n• Сайт-визитка\\n• Лендинг\\n• Сайт для бизнеса\\n• Доработка сайта",
    "bots": "<b>🤖 Telegram-боты</b>\\n• Бот с кнопками и меню\\n• Бот для сбора заявок\\n• Каталог услуг\\n• Автоматизация общения",
    "design": "<b>🎨 Дизайн</b>\\n• Обложки YouTube\\n• Постеры и афиши\\n• Оформление соцсетей\\n• Логотипы",
    "presentations": "<b>📊 Презентации</b>\\n• Учебные презентации\\n• Бизнес-презентации\\n• Оформление слайдов",
}

PRICE_TEXT = (
    "<b>💰 Стартовые цены KIMO PRODUCTION</b>\\n\\n"
    "<b>🌐 Сайты</b>\\n• Сайт-визитка — от 3 000 ₽\\n• Лендинг — от 5 000 ₽\\n• Сайт для бизнеса — от 8 000 ₽\\n\\n"
    "<b>🤖 Telegram-боты</b>\\n• Простой бот — от 1 500 ₽\\n• Бот с разделами — от 3 000 ₽\\n• Бот для заявок — от 4 000 ₽\\n\\n"
    "<b>🎨 Дизайн</b>\\n• Постер/обложка — от 500 ₽\\n• Пост для соцсетей — от 400 ₽\\n• Логотип — от 1 000 ₽\\n\\n"
    "<b>📊 Презентации</b>\\n• До 5 слайдов — от 700 ₽\\n• До 10 слайдов — от 1 200 ₽\\n• До 15 слайдов — от 1 800 ₽\\n\\n"
    "<i>Цена зависит от сложности. Первые пять заказов — скидка 15%.</i>"
)


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "<b>KIMO PRODUCTION</b> ⚡\\nСоздаём. Разрабатываем. Оформляем.\\n\\nВыберите раздел:",
        reply_markup=menu()
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Выберите нужный раздел:", reply_markup=menu())


@dp.callback_query(F.data == "home")
async def home(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text("<b>KIMO PRODUCTION</b> ⚡\\nСоздаём. Разрабатываем. Оформляем.", reply_markup=menu())
    await callback.answer()


@dp.callback_query(F.data == "services")
async def services(callback: CallbackQuery):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌐 Сайты", callback_data="svc_sites")],
        [InlineKeyboardButton(text="🤖 Telegram-боты", callback_data="svc_bots")],
        [InlineKeyboardButton(text="🎨 Дизайн", callback_data="svc_design")],
        [InlineKeyboardButton(text="📊 Презентации", callback_data="svc_presentations")],
        [InlineKeyboardButton(text="🏠 Главное меню", callback_data="home")],
    ])
    await callback.message.edit_text("Выберите направление:", reply_markup=keyboard)
    await callback.answer()


@dp.callback_query(F.data.startswith("svc_"))
async def service_detail(callback: CallbackQuery):
    key = callback.data.replace("svc_", "")
    await callback.message.edit_text(SERVICES.get(key, "Раздел скоро появится."), reply_markup=back_menu())
    await callback.answer()


@dp.callback_query(F.data == "prices")
async def prices(callback: CallbackQuery):
    await callback.message.edit_text(PRICE_TEXT, reply_markup=back_menu())
    await callback.answer()


@dp.callback_query(F.data == "portfolio")
async def portfolio(callback: CallbackQuery):
    await callback.message.edit_text(
        "<b>🖼 Портфолио KIMO PRODUCTION</b>\\n\\n"
        "Примеры работ и демонстрационные концепты публикуются в нашем Telegram-канале. "
        "Демонстрационные концепты не являются отзывами или коммерческими кейсами.",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Открыть канал", url=CHANNEL_URL)],
            [InlineKeyboardButton(text="🏠 Главное меню", callback_data="home")],
        ])
    )
    await callback.answer()


@dp.callback_query(F.data == "order")
async def order_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(OrderForm.service)
    await callback.message.edit_text("📝 <b>Новая заявка</b>\\n\\nКакая услуга вам нужна: сайт, Telegram-бот, дизайн или презентация?")
    await callback.answer()


@dp.message(OrderForm.service)
async def order_service(message: Message, state: FSMContext):
    await state.update_data(service=message.text or "Не указано")
    await state.set_state(OrderForm.details)
    await message.answer("Расскажите подробнее, что нужно сделать и какие есть пожелания?")


@dp.message(OrderForm.details)
async def order_details(message: Message, state: FSMContext):
    await state.update_data(details=message.text or "Не указано")
    await state.set_state(OrderForm.contact)
    await message.answer("Оставьте контакт для связи: @username или номер телефона.")


@dp.message(OrderForm.contact)
async def order_contact(message: Message, state: FSMContext):
    data = await state.get_data()
    user = message.from_user
    username = f"@{user.username}" if user.username else "не указан"
    admin_message = (
        "🔔 <b>Новая заявка KIMO PRODUCTION</b>\\n\\n"
        f"<b>Услуга:</b> {data.get('service', '—')}\\n"
        f"<b>Задача:</b> {data.get('details', '—')}\\n"
        f"<b>Контакт:</b> {message.text or 'не указан'}\\n"
        f"<b>Telegram:</b> {username}\\n"
        f"<b>User ID:</b> <code>{user.id}</code>"
    )
    try:
        await bot.send_message(ADMIN_ID, admin_message)
    except Exception:
        logging.exception("Не удалось отправить заявку администратору")
        await message.answer("Не удалось передать заявку. Попробуйте позже или напишите в наш канал.")
        await state.clear()
        return
    await message.answer("✅ Спасибо! Заявка отправлена. Мы свяжемся с вами.", reply_markup=menu())
    await state.clear()


@dp.message()
async def fallback(message: Message):
    await message.answer("Воспользуйтесь кнопками меню:", reply_markup=menu())


async def main():
    logging.info("KIMO PRODUCTION bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
