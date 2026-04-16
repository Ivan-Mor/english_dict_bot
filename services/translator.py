from googletrans import Translator


class TranslationError(Exception):
    """Base exception for translation service errors."""


class TranslationConnectionError(TranslationError):
    """Raised when translation fails due to a connection problem."""


async def translate_text(text: str, source_lang: str, dest_lang: str) -> str:
    if not text or not text.strip():
        raise TranslationError("Пустой текст для перевода.")
    translator = Translator()

    try:
        result = await translator.translate(
            text,
            src=source_lang,
            dest=dest_lang,
        )
    except (ConnectionError, ConnectionAbortedError):
        raise TranslationConnectionError("Ошибка соединения с сервером")
    except Exception:
        raise TranslationError("Не удалось выполнить перевод")

    translated_text = getattr(result, "text", None)
    if not translated_text:
        raise TranslationError("Сервер вернул пустой ответ")

    return translated_text


async def translate_rus_engl(user_text):
    return await translate_text(text=user_text, source_lang="ru", dest_lang="en")


async def translate_engl_rus(user_text):
    return await translate_text(text=user_text, source_lang="en", dest_lang="ru")
