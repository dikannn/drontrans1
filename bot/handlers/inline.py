import hashlib
from aiogram import Dispatcher, types
from ..db import DB
from ..config import settings
from ..services.translator import TranslatorService, TranslationError

db = DB()
translator = TranslatorService(settings.libre_url, settings.libre_api_key)

async def inline_query(iq: types.InlineQuery):
    query = (iq.query or "").strip()
    if not query:
        return
    user_lang = db.get_target_lang(iq.from_user.id) or settings.default_target_lang or "ru"
    try:
        translated, src, dest = translator.detect_and_translate(
            text=query,
            user_target=user_lang,
            default_target=settings.default_target_lang or "ru",
            fixed_source=(settings.default_source_lang or None),
        )
    except TranslationError:
        return  # silently ignore in inline

    result_id = hashlib.md5((query + dest).encode()).hexdigest()
    content = types.InputTextMessageContent(
        message_text=f"*{src} → {dest}*\n{translated}",
        parse_mode="Markdown",
    )
    item = types.InlineQueryResultArticle(
        id=result_id,
        title=f"{src} → {dest}",
        description=translated[:100],
        input_message_content=content,
    )
    await iq.answer([item], cache_time=0, is_personal=True)

def register(dp: Dispatcher):
    dp.register_inline_handler(inline_query)
