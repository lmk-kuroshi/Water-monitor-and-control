# controllers/api_pond_controller.py
from flask import Blueprint, request, jsonify, session
from services.pond_service import get_ponds_by_user, add_pond, get_pond_by_id, update_pond_settings

pond_api = Blueprint('pond_api', __name__, url_prefix='/api/ponds')

@pond_api.route('/list', methods=['GET'])
def list_ponds():
    user_id = request.args.get('user_id')
    print(user_id)
    if not user_id:
        return jsonify({'error': 'User id is required'}), 400
    ponds = get_ponds_by_user(user_id)
    return jsonify(ponds), 200

@pond_api.route('/add', methods=['POST'])
def add_pond_endpoint():
    data = request.get_json()
    name = data.get('name')
    user_id = data.get('user_id')
    low_ph_warning = float(data.get("low_ph_warning", 6.0))
    high_ph_warning = float(data.get("high_ph_warning", 8.0))
    low_temp_warning = float(data.get("low_temp_warning", 20.0))
    high_temp_warning = float(data.get("high_temp_warning", 30.0))
    if not user_id:
        return jsonify({'error': 'User id is required'}), 400
    if not name:
        return jsonify({'error': 'Pond name is required'}), 400
    success = add_pond(user_id, name, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning)
    if success:
        return jsonify({'message': 'Pond created successfully'}), 201
    else:
        return jsonify({'error': 'Failed to create pond'}), 500

@pond_api.route('/<int:pond_id>', methods=['GET'])
def pond_details(pond_id):
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({'error': 'User id is required'}), 400
    pond = get_pond_by_id(pond_id, user_id)
    if pond:
        return jsonify(pond), 200
    else:
        return jsonify({'error': 'Pond not found or access denied'}), 404

@pond_api.route('/<int:pond_id>/update', methods=['PUT'])
def update_pond(pond_id):
    data = request.get_json()
    user_id = data.get("user_id")
    if not user_id:
        return jsonify({'error': 'User id is required'}), 400
    try:
        low_ph_warning = float(data.get("low_ph_warning"))
        high_ph_warning = float(data.get("high_ph_warning"))
        low_temp_warning = float(data.get("low_temp_warning"))
        high_temp_warning = float(data.get("high_temp_warning"))
    except Exception as e:
        return jsonify({'error': 'Invalid input for warning levels'}), 400

    success = update_pond_settings(pond_id, user_id, low_ph_warning, high_ph_warning, low_temp_warning, high_temp_warning)
    if success:
        return jsonify({'message': 'Pond settings updated successfully'}), 200
    else:
        return jsonify({'error': 'Failed to update pond settings'}), 500
