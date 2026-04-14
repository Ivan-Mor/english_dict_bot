from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command, or_f
from aiogram.fsm.context import FSMContext

from keyboards.reply import start_kb
from services.translator import trans_rus_engl, trans_engl_rus
from states.user_states import TranslateStates

user_private_router = Router()


@user_private_router.message(or_f(CommandStart(), F.text == "🚀 Старт"))
async def start_btn(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Hello🖖", reply_markup=start_kb)


@user_private_router.message(or_f(Command("stop"), F.text == "⛔ Стоп"))
async def stop_btn(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Перевод остановлен, для старта используйте /start.\n")


@user_private_router.message(or_f(Command("translate_rus"), F.text == "🇷🇺 → 🇬🇧"))
async def transl_rus_engl_btn(message: Message, state: FSMContext):
    await state.set_state(TranslateStates.waiting_rus_text)
    await message.answer("Введите сообщение для перевода с русского на английский:\n")


@user_private_router.message(TranslateStates.waiting_rus_text)
async def process_transl_rus_engl(message: Message, state: FSMContext):
    rus_text = message.text
    if rus_text is not None:
        translated_text = await trans_rus_engl(rus_text)
    else:
        await message.answer(text="Введите текст!")
        return
    await message.answer(f"Перевод: {translated_text}")


@user_private_router.message(or_f(Command("translate_engl"), F.text == "🇬🇧 → 🇷🇺"))
async def transl_engl_rus_btn(message: Message, state: FSMContext):
    await state.set_state(TranslateStates.waiting_eng_text)
    await message.answer("Введите сообщение для перевода c английского на русский:\n")


@user_private_router.message(TranslateStates.waiting_eng_text)
async def process_transl_engl_rus_btn(message: Message, state: FSMContext):
    engl_text = message.text
    if engl_text is not None:
        translated_text = await trans_engl_rus(engl_text)
    else:
        await message.answer("Введите текст!")
        return
    await message.answer(f"Перевод: {translated_text}")


# @user_private_router.message(or_f(Command('convert_to_mp3'), F.text == "🎧 В MP3"))
# async def transfer_to_mp3(message: Message):
#     await message.answer("Конвертируйте только что переведенное сообщение в аудио.\n")
