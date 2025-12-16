# app.py
from flask import Flask
from flask_cors import CORS
import threading
from controllers.api_user_controller import user_api
from controllers.api_ph_controller import ph_api
from controllers.api_pond_controller import pond_api
from controllers.api_cover_controller import cover_api
from services.serial_service import start_serial_thread_auto

app = Flask(__name__)
CORS(app, supports_credentials=True)
app.secret_key = 'your_secret_key_here'

app.register_blueprint(ph_api)
app.register_blueprint(user_api)
app.register_blueprint(pond_api)
app.register_blueprint(cover_api)

if __name__ == '__main__':
    start_serial_thread_auto()
    app.run(host='0.0.0.0', port=5000, debug=False)

