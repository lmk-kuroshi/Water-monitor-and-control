# services/user_services.py
from models.database import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash

def register_user(username, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    hashed_password = generate_password_hash(password)
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
        conn.commit()
    except Exception as e:
        conn.close()
        return False, str(e)
    conn.close()
    return True, "User registered successfully."

def authenticate_user(username, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    if user and check_password_hash(user["password"], password):
        return True, dict(user)
    else:
        return False, "Invalid username or password."
