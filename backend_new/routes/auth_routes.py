"""
Authentication Routes
Handles user registration, login, and profile management
"""

from flask import Blueprint, request, jsonify
import bcrypt
import datetime
import re

from config import users_col
from utils.jwt_auth import generate_token, token_required

auth_bp = Blueprint('auth', __name__)

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    return True, ""

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'password']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing field: {field}"}), 400
        
        name = data['name'].strip()
        email = data['email'].strip().lower()
        password = data['password']
        
        # Validate email
        if not validate_email(email):
            return jsonify({"error": "Invalid email format"}), 400
        
        # Validate password
        is_valid, msg = validate_password(password)
        if not is_valid:
            return jsonify({"error": msg}), 400
        
        # Check if user already exists
        if users_col.find_one({"email": email}):
            return jsonify({"error": "Email already registered"}), 409
        
        # Hash password
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        
        # Create user document
        user_doc = {
            "name": name,
            "email": email,
            "password": hashed_password,
            "role": "user",
            "created_at": datetime.datetime.utcnow(),
            "last_login": None,
            "scan_count": 0
        }
        
        # Insert user
        result = users_col.insert_one(user_doc)
        user_id = result.inserted_id
        
        # Generate token
        token = generate_token(user_id)
        
        return jsonify({
            "success": True,
            "message": "Registration successful",
            "token": token,
            "user": {
                "id": str(user_id),
                "name": name,
                "email": email,
                "role": "user"
            }
        }), 201
        
    except Exception as e:
        return jsonify({"error": f"Registration failed: {str(e)}"}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if 'email' not in data or 'password' not in data:
            return jsonify({"error": "Email and password required"}), 400
        
        email = data['email'].strip().lower()
        password = data['password']
        
        # Find user
        user = users_col.find_one({"email": email})
        
        if not user:
            return jsonify({"error": "Invalid credentials"}), 401
        
        # Verify password
        if not bcrypt.checkpw(password.encode('utf-8'), user['password']):
            return jsonify({"error": "Invalid credentials"}), 401
        
        # Update last login
        users_col.update_one(
            {"_id": user["_id"]},
            {"$set": {"last_login": datetime.datetime.utcnow()}}
        )
        
        # Generate token
        token = generate_token(user["_id"])
        
        return jsonify({
            "success": True,
            "message": "Login successful",
            "token": token,
            "user": {
                "id": str(user["_id"]),
                "name": user["name"],
                "email": user["email"],
                "role": user.get("role", "user"),
                "scan_count": user.get("scan_count", 0)
            }
        }), 200
        
    except Exception as e:
        return jsonify({"error": f"Login failed: {str(e)}"}), 500

@auth_bp.route('/me', methods=['GET'])
@token_required
def get_current_user(current_user):
    """Get current user profile"""
    return jsonify({
        "success": True,
        "user": {
            "id": str(current_user["_id"]),
            "name": current_user["name"],
            "email": current_user["email"],
            "role": current_user.get("role", "user"),
            "scan_count": current_user.get("scan_count", 0),
            "created_at": current_user["created_at"].isoformat(),
            "last_login": current_user.get("last_login").isoformat() if current_user.get("last_login") else None
        }
    }), 200

@auth_bp.route('/update-profile', methods=['PUT'])
@token_required
def update_profile(current_user):
    """Update user profile"""
    try:
        data = request.get_json()
        
        update_fields = {}
        
        # Update name if provided
        if 'name' in data:
            update_fields['name'] = data['name'].strip()
        
        # Update password if provided
        if 'password' in data:
            is_valid, msg = validate_password(data['password'])
            if not is_valid:
                return jsonify({"error": msg}), 400
            
            hashed_password = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())
            update_fields['password'] = hashed_password
        
        if not update_fields:
            return jsonify({"error": "No fields to update"}), 400
        
        # Update user
        users_col.update_one(
            {"_id": current_user["_id"]},
            {"$set": update_fields}
        )
        
        return jsonify({
            "success": True,
            "message": "Profile updated successfully"
        }), 200
        
    except Exception as e:
        return jsonify({"error": f"Update failed: {str(e)}"}), 500
