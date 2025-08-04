from flask import Blueprint, request, jsonify
from models.user import User
from werkzeug.exceptions import BadRequest

users_blueprint = Blueprint('users', __name__)

@users_blueprint.route('/')
def home():
    return jsonify({"message": "User Management System"})

@users_blueprint.route('/users', methods=['GET'])
def get_all_users():
    users = User.get_all()
    return jsonify(users)

@users_blueprint.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.get_by_id(user_id)
    if user:
        return jsonify({
            'id': user[0],
            'name': user[1],
            'email': user[2]
        })
    return jsonify({"error": "User not found"}), 404

@users_blueprint.route('/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        if not all(key in data for key in ['name', 'email', 'password']):
            raise BadRequest("Missing required fields")
        
        user_id = User.create(data['name'], data['email'], data['password'])
        return jsonify({"message": "User created", "user_id": user_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@users_blueprint.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    try:
        data = request.get_json()
        if not data:
            raise BadRequest("No data provided")
        
        updated = User.update(
            user_id,
            name=data.get('name'),
            email=data.get('email')
        )
        
        if updated:
            return jsonify({"message": "User updated"})
        return jsonify({"error": "User not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@users_blueprint.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    deleted = User.delete(user_id)
    if deleted:
        return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404

@users_blueprint.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Please provide a name to search"}), 400
    
    users = User.search_by_name(name)
    return jsonify(users)

@users_blueprint.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        if not all(key in data for key in ['email', 'password']):
            raise BadRequest("Email and password required")
        
        user = User.verify_login(data['email'], data['password'])
        if user:
            return jsonify({
                "status": "success",
                "user_id": user[0],
                "name": user[1]
            })
        return jsonify({"status": "failed", "error": "Invalid credentials"}), 401
    except Exception as e:
        return jsonify({"error": str(e)}), 400