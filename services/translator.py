from googletrans import Translator
from gtts import gTTS

async def trans_rus_engl(user_text: str):
    translator = Translator()
    translated = await translator.translate(user_text, src="ru", dest="en")
    translated_text = translated.text
    return translated_text


async def trans_engl_rus(user_text: str):
    translator = Translator()
    translated = await translator.translate(user_text, src="en", dest="ru")
    translated_text = translated.text
    return translated_text