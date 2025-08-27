# Telegram Translator Bot (Railway-ready)

Lightweight Telegram translator bot with auto language detection. Deploys cleanly to Railway using Nixpacks.

## ✨ Features
- Auto-detects input language and translates to your preferred target (defaults to **ru**).
- Commands to set target language (`/to en`, `/to ru`, etc.).
- Optional LibreTranslate backend (self-host or SaaS). Falls back to googletrans.
- Inline mode: type `@your_bot <text>` anywhere to get instant translations.
- Simple SQLite to remember each user's default target language.
- Clean logs and graceful error handling.

---

## 🧰 Quick Start (Local)

1) **Create a bot** with [@BotFather] and grab the token.

2) Clone the repo and create `.env` from the example:
```bash
cp .env.example .env
# put your BOT_TOKEN=... into .env
```

3) Create virtual env and run:
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python bot/main.py
```

---

## 🚀 Deploy to Railway

1) Push this repo to **GitHub**.

2) In **Railway**: New Project → Deploy from GitHub → select the repo.

3) In **Variables**, add at least:
```
BOT_TOKEN=123456:ABC...your_token
ADMIN_IDS=2077435020,526422258,387939287
DEFAULT_TARGET_LANG=ru
```
_(Optional)_ if you run your own LibreTranslate or use a provider:
```
LIBRETRANSLATE_URL=https://your-libretranslate.example
LIBRETRANSLATE_API_KEY=your_key_if_required
```

4) Deploy. Logs should show:
```
Starting bot...
Run polling for bot @your_bot
```

> **Important:** Run only **one** instance. If you see
`Conflict: terminated by other getUpdates request`, it means another instance is already polling. Stop duplicates.

---

## 🗺️ Commands

- `/start` — welcome + help
- `/help`  — usage guide
- `/to <lang>` — set your default target language (e.g., `/to en`)
- Inline mode — type `@your_bot hello world` in any chat

Supported language tags follow ISO 639‑1 (e.g., `ru`, `en`, `de`, `fr`, `es`, `it`, `pt`, `uk`, `tr`, ...).

---

## 🔧 Env Vars

- `BOT_TOKEN` (**required**)
- `ADMIN_IDS` — comma-separated Telegram IDs for error pings (optional)
- `DEFAULT_TARGET_LANG` — default user target (defaults to `ru` if not set)
- `DEFAULT_SOURCE_LANG` — force a fixed source (leave empty for autodetect)
- `LIBRETRANSLATE_URL` / `LIBRETRANSLATE_API_KEY` — optional backend
- `LOG_LEVEL` — `DEBUG`, `INFO`, `WARNING`

---

## 🧪 Example

Send:
```
Hi! How are you?
```
Bot detects `en` and (by default) replies in **ru**:
```
Привет! Как дела?
```

Send:
```
Здравствуйте! Что по плану?
```
Bot detects `ru` and replies in **en** (the "opposite" default) unless you set `/to ru` explicitly.

---

## 📄 License

MIT. Use freely.
