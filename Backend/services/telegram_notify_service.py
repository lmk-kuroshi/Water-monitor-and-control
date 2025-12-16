# services/telegram_notify_service.py
import requests

TELEGRAM_TOKEN = "7532441678:AAGS76UMRl9onhfE953v5ZD_8Elbtv_9O_I"
CHAT_ID = "7933835768"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }
    response = requests.post(url, data=payload)
    return response.status_code, response.text
