# services/ph_service.py
from models.database import get_db_connection
from datetime import datetime

def log_ph_data(ph_value, temperature, turbidity, pond_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO ph_log (ph_value, temperature, turbidity, measurement_time, pond_id) VALUES (?, ?, ?, ?, ?)",
        (ph_value, temperature, turbidity, now, pond_id)
    )
    conn.commit()
    conn.close()

def get_logs(date_filter=None, pond_id=1):
    conn = get_db_connection()
    cursor = conn.cursor()
    if date_filter:
        cursor.execute(
            "SELECT ph_value, temperature, turbidity, measurement_time FROM ph_log WHERE measurement_time LIKE ? AND pond_id = ?",
            (date_filter + '%', pond_id)
        )
    else:
        cursor.execute(
            "SELECT ph_value, temperature, turbidity, measurement_time FROM ph_log WHERE pond_id = ?",
            (pond_id,)
        )
    logs = cursor.fetchall()
    conn.close()
    # Convert each row (sqlite3.Row) into a dictionary
    return [dict(row) for row in logs]

