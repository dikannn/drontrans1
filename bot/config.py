import os
import logging
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    bot_token: str = os.getenv("BOT_TOKEN", "")
    admin_ids: str = os.getenv("ADMIN_IDS", "")
    default_target_lang: str = os.getenv("DEFAULT_TARGET_LANG", "ru").lower()
    default_source_lang: str = os.getenv("DEFAULT_SOURCE_LANG", "").lower()
    libre_url: str = os.getenv("LIBRETRANSLATE_URL", "").strip()
    libre_api_key: str = os.getenv("LIBRETRANSLATE_API_KEY", "").strip()
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    @property
    def admin_id_list(self):
        if not self.admin_ids:
            return []
        try:
            return [int(x.strip()) for x in self.admin_ids.split(",") if x.strip()]
        except Exception:
            return []

settings = Settings()

logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
