# controllers/api_user_controller.py
from flask import Blueprint, request, jsonify, session
from services.user_service import register_user, authenticate_user

user_api = Blueprint('user_api', __name__, url_prefix='/api/users')

@user_api.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    success, message = register_user(username, password)
    if success:
        return jsonify({"message": "Registration successful"}), 201
    else:
        return jsonify({"error": message}), 400

@user_api.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    success, result = authenticate_user(username, password)
    if success:
        session['user'] = result  # Nếu cần lưu session, hoặc bạn có thể chuyển qua token-based auth
        return jsonify({"message": "Login successful", "user": result})
    else:
        return jsonify({"error": "Invalid username or password"}), 401

@user_api.route('/logout', methods=['POST'])
def logout():
    session.pop('user', None)
    return jsonify({"message": "Logged out successfully"})
