from aiogram.fsm.state import State, StatesGroup


class TranslateStates(StatesGroup):
    waiting_rus_text = State()
    waiting_eng_text = State()
