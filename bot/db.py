import sqlite3
import threading
from typing import Optional

class DB:
    def __init__(self, path="bot.db"):
        self.path = path
        self._lock = threading.Lock()
        self._init()

    def _init(self):
        with self._connect() as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS user_prefs ("
                " chat_id INTEGER PRIMARY KEY,"
                " target_lang TEXT NOT NULL"
                ")"
            )
            conn.commit()

    def _connect(self):
        return sqlite3.connect(self.path, check_same_thread=False)

    def get_target_lang(self, chat_id: int) -> Optional[str]:
        with self._lock, self._connect() as conn:
            cur = conn.execute("SELECT target_lang FROM user_prefs WHERE chat_id = ?", (chat_id,))
            row = cur.fetchone()
            return row[0] if row else None

    def set_target_lang(self, chat_id: int, lang: str):
        with self._lock, self._connect() as conn:
            conn.execute(
                "INSERT INTO user_prefs (chat_id, target_lang) VALUES (?, ?) "
                "ON CONFLICT(chat_id) DO UPDATE SET target_lang=excluded.target_lang",
                (chat_id, lang.lower()),
            )
            conn.commit()
