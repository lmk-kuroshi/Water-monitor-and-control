# services/pano_service.py

import serial
import time
from config import ACTUATOR_SERIAL_PORT, BAUD_RATE

def send_command(cmd, timeout=5):
    """
    Send a command string to Arduino and read single-line response.
    cmd: string without newline, e.g. "OPEN", "MEASURE", "STATUS"
    Returns the response line (str) or None on error.
    """
    try:
        ser = serial.Serial(ACTUATOR_SERIAL_PORT, BAUD_RATE, timeout=2)
        time.sleep(3)
        ser.write(b"OPEN\n")
        time.sleep(1)
        line = ser.readline().decode('utf-8').strip()
        return line
    except Exception as e:
        print("Serial error:", e)
        return None

def open_cover():
    try:
        ser = serial.Serial(ACTUATOR_SERIAL_PORT, BAUD_RATE)
        time.sleep(3)
        ser.write(b"OPEN\n")
        time.sleep(1)
        while True:
            line = ser.readline().decode('utf-8').strip()
            if not line:
                continue
            if "STATE:OPENED" in line:
                result = line
                break
        return result
    except Exception as e:
        print("Serial error:", e)
        return None

def close_cover():
    try:
        ser = serial.Serial(ACTUATOR_SERIAL_PORT, BAUD_RATE)
        time.sleep(3)
        ser.write(b"CLOSE\n")
        while True:
            line = ser.readline().decode('utf-8').strip()
            if not line:
                continue
            if "STATE:CLOSED" in line:
                result = line
                break
        return result
    except Exception as e:
        print("Serial error:", e)
        return None

def get_cover_status():
    """Send STATUS and parse 'STATE:OPENED' or 'STATE:CLOSED'.
    reply = send_command("STATUS")
    if reply and reply.startswith("STATE:"):
        return reply.split(":",1)[1]
    return None"""
    try:
        ser = serial.Serial(ACTUATOR_SERIAL_PORT, BAUD_RATE, timeout=2)
        ser.write(b"STATUS\n")
        time.sleep(1)
        line = ser.readline().decode('utf-8').strip()
        return line
    except Exception as e:
        print("Serial error:", e)
        return None
        
def change_water():
    try:
        ser = serial.Serial(ACTUATOR_SERIAL_PORT, BAUD_RATE, timeout=2)
        time.sleep(3)
        print("here")
        ser.write(b"CHANGEWATER\n")
        while True:
            line = ser.readline().decode('utf-8').strip()
            if not line:
                continue
            if "Refill done" in line:
                result = line
                break
        return result
    except Exception as e:
        print("Serial error:", e)
        return None
    
