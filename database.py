import sqlite3

DB_NAME = "knowledge_assistant.db"


def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS knowledge (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_knowledge(title: str, content: str, category: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO knowledge (title, content, category) VALUES (?, ?, ?)",
        (title, content, category)
    )
    conn.commit()
    conn.close()


def fetch_all_knowledge():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, title, content, category, created_at FROM knowledge ORDER BY created_at DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


def delete_knowledge(note_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM knowledge WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()