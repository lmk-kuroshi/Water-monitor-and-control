# services/pond_service.py
import sqlite3
from models.database import get_db_connection

def get_ponds_by_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning
        FROM ponds
        WHERE user_id = ?
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    ponds = []
    for row in rows:
        ponds.append({
            "id": row['id'],
            "name": row['name'],
            "low_ph_warning": row['low_ph_warning'],
            "high_ph_warning": row['high_ph_warning'],
            "low_temp_warning": row['low_temp_warning'],
            "high_temp_warning": row['high_temp_warning']
        })
    return ponds

def add_pond(user_id, name, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO ponds (user_id, name, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, name, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning))
        conn.commit()
    except Exception as e:
        print("Error adding pond:", e)
        conn.close()
        return False
    conn.close()
    return True

def get_pond_by_id(pond_id, user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning
        FROM ponds
        WHERE id = ? AND user_id = ?
    """, (pond_id, user_id))
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return None
    return {
        "id": row['id'],
        "name": row['name'],
        "low_ph_warning": row['low_ph_warning'],
        "high_ph_warning": row['high_ph_warning'],
        "low_temp_warning": row['low_temp_warning'],
        "high_temp_warning": row['high_temp_warning']
    }

def update_pond_settings(pond_id, user_id, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE ponds
            SET low_ph_warning = ?,
                high_ph_warning = ?,
                low_temp_warning = ?,
                high_temp_warning = ?
            WHERE id = ? AND user_id = ?
        """, (low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning, pond_id, user_id))
        conn.commit()
    except Exception as e:
        print("Error updating pond settings:", e)
        conn.close()
        return False
    conn.close()
    return True
