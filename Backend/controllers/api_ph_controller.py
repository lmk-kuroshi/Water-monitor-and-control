# controllers/api_ph_controller.py
import services.serial_service as serial_service
from flask import Blueprint, request, jsonify
from services.ph_service import get_logs
from datetime import datetime

ph_api = Blueprint('ph_api', __name__, url_prefix='/api/ph')
    
@ph_api.route('/logs', methods=['GET'])
def logs():
    date_filter = request.args.get('date_filter')
    logs = get_logs(date_filter)
    return jsonify(logs)

@ph_api.route('/toggle', methods=['POST'])
def toggle():
    # Chuyển đổi trạng thái đo
    state = serial_service.toggle_measurement()
    return jsonify({"measurement_enabled": state})

@ph_api.route('/manual', methods=['POST'])
def measure():
    data = request.get_json()
    pond_id = data.get("pond_id")
    try:
        serial_service.get_measure_manual(pond_id)
        return jsonify({"message":"Manual measurement triggered"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
