from aiogram import types, Dispatcher
from ..config import settings

WELCOME = (
    "👋 Привет! Я переводчик.\n\n"
    "Отправь мне любой текст — я автоматически определю язык и переведу."
)

INSTRUCTION = (
    "📘 Инструкция по боту:\n\n"
    "• Установить язык перевода по умолчанию:\n"
    "  `/to en` — буду переводить в английский\n"
    "  `/to ru` — буду переводить в русский\n\n"
    "• Как я выбираю язык, если ты ничего не настраивал:\n"
    f"  По умолчанию целевой язык: *{settings.default_target_lang or 'ru'}*.\n"
    "  Если пришёл русский — переведу на английский; если не русский — на русский.\n\n"
    "• Inline-режим: в любом чате набери `@имя_бота <текст>` и сразу получи перевод.\n\n"
    "• Примеры:\n"
    "  Ты: `Hello!` → Я: `Привет!`\n"
    "  Ты: `Как дела?` → Я: `How are you?`\n\n"
    "Команды:\n"
    "  `/start` — приветствие и инструкция\n"
    "  `/help`  — краткая справка\n"
    "  `/to <код>` — задать язык перевода (напр., `/to de`)"
)

async def cmd_start(msg: types.Message):
    await msg.answer(WELCOME)
    await msg.answer(INSTRUCTION, parse_mode="Markdown")

async def cmd_help(msg: types.Message):
    await msg.answer(INSTRUCTION, parse_mode="Markdown")

def register(dp: Dispatcher):
    dp.register_message_handler(cmd_start, commands=["start"])
    dp.register_message_handler(cmd_help, commands=["help"])
