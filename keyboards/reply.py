from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

start_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🇷🇺 → 🇬🇧"),
            KeyboardButton(text="🇬🇧 → 🇷🇺"),
        ],
        [
            KeyboardButton(text="🎧 В MP3"),  # todo
        ],
        [
            KeyboardButton(text="⛔ Стоп"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выбери действие 👇",
)
