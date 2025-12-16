# controllers/api_cover_controller.py

from flask import Blueprint, jsonify
from services.cover_service import open_cover, close_cover, get_cover_status, change_water

cover_api = Blueprint('cover_api', __name__, url_prefix='/api/cover')

@cover_api.route('/open', methods=['POST'])
def api_open():
    """API to open the cover."""
    state = open_cover()  # e.g. "OPENED"
    if state:
        return jsonify({"status": state.lower()}), 200
    return jsonify({"error": "Failed to open cover"}), 500

@cover_api.route('/close', methods=['POST'])
def api_close():
    """API to close the cover."""
    state = close_cover()
    if state:
        return jsonify({"status": state.lower()}), 200
    return jsonify({"error": "Failed to close cover"}), 500

@cover_api.route('/status', methods=['GET'])
def api_status():
    """API to get current cover status."""
    state = get_cover_status()
    if state:
        return jsonify({"status": state.lower()}), 200
    return jsonify({"error": "Unknown cover status"}), 500

@cover_api.route('/changewater', methods=['POST'])
def api_changewater():
    try:
        result = change_water()
        return jsonify({'status':'ok','detail': result}), 200
    except Exception as e:
        return jsonify({'status':'error','error': str(e)}), 500
