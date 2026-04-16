from aiogram.types import BotCommand

private_commands = [
    BotCommand(command="start", description="Привет, я бот переводчик!"),
    BotCommand(
        command="translate_rus",
        description="Перевод сообщения с русского на английский",
    ),
    BotCommand(
        command="translate_engl",
        description="Перевод сообщения с английского на русский",
    ),
    BotCommand(
        command="convert_to_mp3", description="Конвертировать в mp.3 файл"
    ),  # todo
    BotCommand(command="stop", description="Прекратить работу"),
]
