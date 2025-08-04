from database import db_cursor
from utils.security import hash_password, verify_password

class User:
    @staticmethod
    def create(name, email, password):
        password_hash = hash_password(password)
        with db_cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (name, email, password_hash)
            )
            return cursor.lastrowid

    @staticmethod
    def get_all():
        with db_cursor() as cursor:
            cursor.execute("SELECT id, name, email FROM users")
            return cursor.fetchall()

    @staticmethod
    def get_by_id(user_id):
        with db_cursor() as cursor:
            cursor.execute(
                "SELECT id, name, email FROM users WHERE id = ?", 
                (user_id,)
            )
            return cursor.fetchone()

    @staticmethod
    def get_by_email(email):
        with db_cursor() as cursor:
            cursor.execute(
                "SELECT id, name, email, password_hash FROM users WHERE email = ?", 
                (email,)
            )
            return cursor.fetchone()

    @staticmethod
    def update(user_id, name=None, email=None):
        updates = []
        params = []
        if name:
            updates.append("name = ?")
            params.append(name)
        if email:
            updates.append("email = ?")
            params.append(email)
        
        if not updates:
            return False
            
        params.append(user_id)
        query = f"UPDATE users SET {', '.join(updates)} WHERE id = ?"
        
        with db_cursor() as cursor:
            cursor.execute(query, params)
            return cursor.rowcount > 0

    @staticmethod
    def delete(user_id):
        with db_cursor() as cursor:
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            return cursor.rowcount > 0

    @staticmethod
    def search_by_name(name):
        with db_cursor() as cursor:
            cursor.execute(
                "SELECT id, name, email FROM users WHERE name LIKE ?",
                (f'%{name}%',)
            )
            return cursor.fetchall()

    @staticmethod
    def verify_login(email, password):
        user = User.get_by_email(email)
        if user and verify_password(password, user[3]):
            return user
        return None