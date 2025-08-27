import logging
from typing import Optional, Tuple
import requests

try:
    from googletrans import Translator as GoogleTranslator
except Exception:  # pragma: no cover
    GoogleTranslator = None

log = logging.getLogger("translator")

class TranslationError(Exception):
    pass

class TranslatorService:
    def __init__(self, libre_url: str = "", libre_api_key: str = ""):
        self.libre_url = libre_url.rstrip("/") if libre_url else ""
        self.libre_api_key = libre_api_key or ""
        self.g = GoogleTranslator() if GoogleTranslator else None

    def _libre_headers(self):
        headers = {"Content-Type": "application/json"}
        if self.libre_api_key:
            headers["Authorization"] = f"Bearer {self.libre_api_key}"
        return headers

    def detect_lang(self, text: str) -> Optional[str]:
        text = (text or "").strip()
        if not text:
            return None
        # Try LibreTranslate detect
        if self.libre_url:
            try:
                r = requests.post(
                    f"{self.libre_url}/detect",
                    json={"q": text},
                    headers=self._libre_headers(),
                    timeout=8,
                )
                r.raise_for_status()
                data = r.json()
                if isinstance(data, list) and data:
                    # take the most confident
                    return data[0].get("language")
            except Exception as e:
                log.warning("Libre detect failed: %s", e)
        # Fallback to googletrans
        if self.g:
            try:
                det = self.g.detect(text)
                if det and det.lang:
                    return det.lang
            except Exception as e:
                log.warning("Google detect failed: %s", e)
        return None

    def translate(self, text: str, src: Optional[str], dest: str) -> str:
        text = (text or "").strip()
        if not text:
            raise TranslationError("Empty text")
        dest = (dest or "").lower()
        src = (src or "").lower() if src else None

        # Try LibreTranslate first if configured
        if self.libre_url:
            payload = {"q": text, "source": src or "auto", "target": dest, "format": "text"}
            try:
                r = requests.post(
                    f"{self.libre_url}/translate",
                    json=payload,
                    headers=self._libre_headers(),
                    timeout=12,
                )
                r.raise_for_status()
                data = r.json()
                if isinstance(data, dict) and data.get("translatedText"):
                    return data["translatedText"]
            except Exception as e:
                log.warning("Libre translate failed: %s", e)

        # Fallback to googletrans
        if not self.g:
            raise TranslationError("No translation backend available.")
        try:
            res = self.g.translate(text, src=src or "auto", dest=dest)
            return res.text
        except Exception as e:
            log.error("Google translate error: %s", e)
            raise TranslationError(str(e))

    def smart_target(self, src_lang: Optional[str], default_target: str) -> str:
        # If source is ru -> translate to en by default; else translate to ru by default
        if not src_lang:
            return default_target or "ru"
        if src_lang.startswith("ru"):
            return "en" if default_target in ("ru", "", None) else default_target
        return default_target or "ru"

    def detect_and_translate(self, text: str, user_target: Optional[str], default_target: str, fixed_source: Optional[str]) -> Tuple[str, str, str]:
        src_lang = fixed_source or self.detect_lang(text) or None
        target_lang = (user_target or self.smart_target(src_lang, default_target or "ru")).lower()
        translated = self.translate(text, src=src_lang, dest=target_lang)
        return translated, src_lang or "auto", target_lang
