import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.utils import executor

from .config import settings
from .handlers import start as start_handlers
from .handlers import translate as translate_handlers
from .handlers import inline as inline_handlers

log = logging.getLogger("main")

async def on_startup(dp: Dispatcher):
    bot = dp.bot
    me = await bot.get_me()
    # Set command menu
    await bot.set_my_commands([
        types.BotCommand("start", "Начать"),
        types.BotCommand("help", "Справка"),
        types.BotCommand("to", "Установить язык перевода (/to en)"),
    ])
    log.info("Bot started as @%s (%s)", me.username, me.id)
    # Notify admins
    for admin_id in settings.admin_id_list:
        try:
            await bot.send_message(admin_id, f"✅ Бот @{me.username} запущен.")
        except Exception:
            pass

async def on_shutdown(dp: Dispatcher):
    log.info("Shutting down...")
    await dp.storage.close()
    await dp.storage.wait_closed()

def main():
    if not settings.bot_token:
        print("ERROR: BOT_TOKEN is not set", file=sys.stderr)
        sys.exit(1)

    loop = asyncio.get_event_loop()
    if sys.platform != "win32":
        try:
            import uvloop
            uvloop.install()
        except Exception:
            pass

    bot = Bot(token=settings.bot_token, parse_mode=types.ParseMode.HTML)
    dp = Dispatcher(bot, storage=MemoryStorage())

    # Register handlers
    start_handlers.register(dp)
    translate_handlers.register(dp)
    inline_handlers.register(dp)

    executor.start_polling(dp, on_startup=on_startup, on_shutdown=on_shutdown, skip_updates=True)

if __name__ == "__main__":
    main()
