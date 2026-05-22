import sqlite3
import csv


def create_db():

    conn = sqlite3.connect("chat.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mode TEXT,
        question TEXT,
        answer TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()



def save_chat(mode, question, answer):

    conn = sqlite3.connect("chat.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats
        (mode,question,answer)
        VALUES(?,?,?)
        """,
        (mode, question, answer)
    )

    conn.commit()
    conn.close()



def get_history():

    conn = sqlite3.connect("chat.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, mode, question, answer, created_at
    FROM chats
    ORDER BY id DESC
    LIMIT 50
    """)

    history = cursor.fetchall()

    conn.close()

    return history