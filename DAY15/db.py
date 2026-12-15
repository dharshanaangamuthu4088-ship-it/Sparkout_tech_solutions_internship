
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "chat_history.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            sources TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_chat(question, answer, sources):
    connection = get_connection()

    connection.execute(
        """
        INSERT INTO chat_history (question, answer, sources)
        VALUES (?, ?, ?)
        """,
        (question, answer, ",".join(sources))
    )

    connection.commit()
    connection.close()


def get_all_chats():
    connection = get_connection()

    cursor = connection.execute(
        "SELECT * FROM chat_history ORDER BY id DESC"
    )

    chats = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return chats
