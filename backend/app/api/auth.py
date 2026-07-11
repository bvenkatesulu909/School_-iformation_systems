from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from .. import db
from ..models import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    role = data.get('role')
    phone = data.get('phone')
    password = data.get('password')
    
    if not all([name, role, phone, password]):
        return jsonify({'msg': 'Missing required fields'}), 400
    
    if User.query.filter_by(phone=phone).first():
        return jsonify({'msg': 'User with this phone already exists'}), 409
    
    if role not in ['admin', 'teacher', 'accountant', 'principal']:
        return jsonify({'msg': 'Invalid role'}), 400
    
    new_user = User(name=name, role=role, phone=phone)
    new_user.set_password(password)
    
    db.session.add(new_user)
    db.session.commit()
    
    access_token = create_access_token(identity=new_user.id)
    return jsonify({
        'msg': 'User created successfully',
        'access_token': access_token,
        'user': {
            'id': new_user.id,
            'name': new_user.name,
            'role': new_user.role,
            'phone': new_user.phone
        }
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    phone = data.get('phone')
    password = data.get('password')
    
    if not phone or not password:
        return jsonify({'msg': 'Missing phone or password'}), 400
    
    user = User.query.filter_by(phone=phone).first()
    
    if not user or not user.check_password(password):
        return jsonify({'msg': 'Invalid phone or password'}), 401
    
    access_token = create_access_token(identity=user.id)
    return jsonify({
        'msg': 'Login successful',
        'access_token': access_token,
        'user': {
            'id': user.id,
            'name': user.name,
            'role': user.role,
            'phone': user.phone
        }
    }), 200

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    user = User.query.get_or_404(user_id)
    return jsonify({
        'user': {
            'id': user.id,
            'name': user.name,
            'role': user.role,
            'phone': user.phone
        }
    }), 200