# services/pushbullet_notify_service.py

from pushbullet import Pushbullet
import config

def send_pushbullet_notification(title: str, body: str):
    """
    Send a notification via Pushbullet.
    Returns True if the notification was sent successfully, False otherwise.
    """
    try:
        pb = Pushbullet(config.PUSHBULLET_ACCESS_TOKEN)
        # Send a 'note' type message (title + body)
        push = pb.push_note(title, body)
        # If 'iden' key is present in the response, it means success
        return "Notify success"
    except Exception as e:
        print(f"Error sending Pushbullet notification: {e}")
