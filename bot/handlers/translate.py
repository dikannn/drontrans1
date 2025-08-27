import logging
from aiogram import types, Dispatcher
from ..db import DB
from ..config import settings
from ..services.translator import TranslatorService, TranslationError

log = logging.getLogger(__name__)

db = DB()
translator = TranslatorService(settings.libre_url, settings.libre_api_key)

async def cmd_to(msg: types.Message):
    parts = (msg.get_args() or "").split()
    if not parts:
        return await msg.reply("Укажи язык: например, `/to en`", parse_mode="Markdown")
    lang = parts[0].lower().strip()
    if len(lang) not in (2, 3):
        return await msg.reply("Ожидаю код языка ISO 639-1/2, например: en, ru, de, fr.")
    db.set_target_lang(msg.chat.id, lang)
    await msg.reply(f"Готово! Язык перевода по умолчанию: **{lang}**", parse_mode="Markdown")

async def handle_text(msg: types.Message):
    text = (msg.text or msg.caption or "").strip()
    if not text:
        return
    user_lang = db.get_target_lang(msg.chat.id) or settings.default_target_lang or "ru"
    try:
        translated, src, dest = translator.detect_and_translate(
            text=text,
            user_target=user_lang,
            default_target=settings.default_target_lang or "ru",
            fixed_source=(settings.default_source_lang or None),
        )
    except TranslationError as e:
        log.exception("Translation failed")
        await msg.reply("Не удалось перевести. Попробуй позже.")
        # ping admins
        for admin_id in settings.admin_id_list:
            try:
                await msg.bot.send_message(admin_id, f"❗️ Ошибка перевода: {e}")
            except Exception:
                pass
        return

    reply = f"**{src} → {dest}**\n{translated}"
    await msg.reply(reply, parse_mode="Markdown")

def register(dp: Dispatcher):
    dp.register_message_handler(cmd_to, commands=["to"])
    dp.register_message_handler(handle_text, content_types=types.ContentTypes.TEXT)
