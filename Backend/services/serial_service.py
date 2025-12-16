# services/serial_service.py
import serial
import threading
import time
from config import SERIAL_PORT, BAUD_RATE
from services.ph_service import log_ph_data
from services.telegram_notify_service import send_telegram_message
from services.cover_service import open_cover, close_cover, get_cover_status, change_water
from services.pond_service import get_pond_by_id
from services.pushbullet_notify_service import send_pushbullet_notification
from datetime import datetime

# Global variable to control measurement state
last_measure = {"temperature": None, "ph": None, "timestamp": None}
serial_lock = threading.Lock()

def read_serial_auto():
    pond_id=1
    user_id=1
    pond = get_pond_by_id(pond_id, user_id)
    
    low_ph = pond["low_ph_warning"]
    high_ph = pond["high_ph_warning"]
    low_temp = pond["low_temp_warning"]
    high_temp = pond["high_temp_warning"]


    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
    except Exception as e:
        print("Error opening serial port:", e)
        return

    time.sleep(2)
    while True:
        try:
            ser.write(b"MEASURE\n")
            time.sleep(1)
            line = ser.readline().decode('utf-8').strip()
            # Expected Arduino output: "Temperature: 25.0 C    pH: 7.00"    Turbidity: 100 NTU
            if line and "Temperature:" in line and "pH:" in line and "Turbidity:" in line:
                try:
                    # Extract temperature value between "Temperature:" and " C"
                    temp_part = line.split("Temperature:")[1].split(" C")[0].strip()
                    # Extract pH value after "pH:"
                    ph_part = line.split("pH:")[1].split("Turbidity:")[0].strip()
                    temperature = float(temp_part)
                    if temperature > 80: continue
                    ph_value = float(ph_part)
                    turbidity_part = line.split("Turbidity:")[1].split("NTU")[0].strip()
                    turbidity = float(turbidity_part)
                    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    pond_id = 1
                    print(f"Auto Measurement: Temp={temperature}, pH={ph_value}, Turbidity={turbidity}, Time={now}")
                    log_ph_data(ph_value, temperature, turbidity, pond_id)
                    
                    warn_message = "Warning: "
                    has_alert = False
                    
                    if ph_value < low_ph:
                        warn_message += f"pH low: {ph_value}, threshold: {low_ph} "
                        has_alert = True
                        
                    if ph_value > high_ph:
                        warn_message += f"pH high: {ph_value}, threshold: {high_ph} "
                        has_alert = True
                        
                    if temperature < low_temp:
                        warn_message += f"Temperature low: {temperature}, threshold: {low_temp} "
                        has_alert = True
                        
                    if temperature > high_temp:
                        warn_message += f"Temperature high: {temperature}, threshold: {high_temp} "
                        has_alert = True
                    
                    if has_alert:
                        notify = send_pushbullet_notification("Notify from monitor system", warn_message)
                except Exception as e:
                    print("Parsing error:", e)
        except Exception as e:
            print("Error reading serial:", e)
        time.sleep(1799)

def get_measure_manual(pond_id=1):
    pond_id=1
    user_id=1
    pond = get_pond_by_id(pond_id, user_id)
    
    low_ph = pond["low_ph_warning"]
    high_ph = pond["high_ph_warning"]
    low_temp = pond["low_temp_warning"]
    high_temp = pond["high_temp_warning"]
    
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
        time.sleep(2)
        ser.write(b"MEASURE\n")
        time.sleep(1)
        line = ser.readline().decode('utf-8').strip()
        ser.close()
        if line and "Temperature:" in line and "pH:" in line:
            try:
                # Extract temperature value between "Temperature:" and " C"
                temp_part = line.split("Temperature:")[1].split(" C")[0].strip()
                # Extract pH value after "pH:"
                ph_part = line.split("pH:")[1].split("Turbidity:")[0].strip()
                temperature = float(temp_part)
                ph_value = float(ph_part)
                turbidity_part = line.split("Turbidity:")[1].split("NTU")[0].strip()
                turbidity = float(turbidity_part)
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"Manual Measurement: Temp={temperature}, pH={ph_value}, Turbidity={turbidity}, Time={now}")
                log_ph_data(ph_value, temperature, turbidity, pond_id)
                
                warn_message = "Warning: "
                has_alert = False
                    
                if ph_value < low_ph:
                    warn_message += f"pH low: {ph_value}, threshold: {low_ph} "
                    has_alert = True
                    """change_result = change_water()"""
                        
                if ph_value > high_ph:
                    warn_message += f"pH high: {ph_value}, threshold: {high_ph} "
                    has_alert = True
                    """change_result = change_water()"""
                        
                if temperature < low_temp:
                    warn_message += f"Temperature low: {temperature}, threshold: {low_temp} "
                    has_alert = True
                    """state = close_cover()"""
                        
                if temperature > high_temp:
                    warn_message += f"Temperature high: {temperature}, threshold: {high_temp} "
                    has_alert = True
                    """state = close_cover()"""
                    
                if low_temp < temperature < high_temp:
                    """state = open_cover()"""
                    
                if has_alert:
                    notify = send_pushbullet_notification("Notify from monitor system", warn_message)    
                """if has_alert:
                    send_telegram_message(warn_message)"""
            except Exception as e:
                print("Parsing error:", e)
        else:
            print("No valid measurement data received in manual measurement")
    except Exception as e:
        print("Error reading serial:", e)

def start_serial_thread_auto():
    thread = threading.Thread(target=read_serial_auto, daemon=True)
    thread.start()
    

def toggle_measurement():
    global measurement_enabled
    measurement_enabled = not measurement_enabled
    return measurement_enabled
