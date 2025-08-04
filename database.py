import sqlite3
import bcrypt
from config import Config
from contextlib import contextmanager

_db_connection = None

def init_db():
    global _db_connection
    _db_connection = sqlite3.connect(Config.DATABASE_URI, check_same_thread=False)
    _create_tables()
    _seed_initial_data()

def get_db():
    if not _db_connection:
        init_db()
    return _db_connection

def close_db():
    if _db_connection:
        _db_connection.close()

@contextmanager
def db_cursor():
    conn = get_db()
    cursor = conn.cursor()
    try:
        yield cursor
        conn.commit()
    except:
        conn.rollback()
        raise
    finally:
        cursor.close()

def _create_tables():
    with db_cursor() as cursor:
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
        ''')

def _seed_initial_data():
    from models.user import User
    if not User.get_by_email('john@example.com'):
        User.create('John Doe', 'john@example.com', 'password123')
    if not User.get_by_email('jane@example.com'):
        User.create('Jane Smith', 'jane@example.com', 'secret456')
    if not User.get_by_email('bob@example.com'):
        User.create('Bob Johnson', 'bob@example.com', 'qwerty789')