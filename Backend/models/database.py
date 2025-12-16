# models/database.py
import sqlite3
from config import DATABASE

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 1. users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    # 2. ponds table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ponds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            low_ph_warning REAL,
            high_ph_warning REAL,
            low_temp_warning REAL,
            high_temp_warning REAL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # 3. ph_log table (đã cập nhật thêm cột turbidity)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ph_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ph_value REAL NOT NULL,
            temperature REAL NOT NULL,
            turbidity REAL,
            measurement_time TEXT NOT NULL,
            pond_id INTEGER,
            FOREIGN KEY (pond_id) REFERENCES ponds(id)
        )
    """)

    conn.commit()
    conn.close()

init_db()
