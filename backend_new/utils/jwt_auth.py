"""
JWT Authentication Utility
Handles token generation and validation
"""

import jwt
import datetime
from functools import wraps
from flask import request, jsonify
from config import JWT_SECRET, JWT_EXPIRY_HOURS, users_col
from bson import ObjectId

def generate_token(user_id):
    """Generate JWT token for user"""
    now = datetime.datetime.now(datetime.UTC)
    payload = {
        "user_id": str(user_id),
        "exp": now + datetime.timedelta(hours=JWT_EXPIRY_HOURS),
        "iat": now
    }
    
    token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
    return token

def token_required(f):
    """Decorator to protect routes with JWT authentication"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Get token from Authorization header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({"error": "Invalid token format"}), 401
        
        if not token:
            return jsonify({"error": "Token is missing"}), 401
        
        try:
            # Decode token
            payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
            user_id = payload["user_id"]
            
            # Get user from database
            current_user = users_col.find_one({"_id": ObjectId(user_id)})
            
            if not current_user:
                return jsonify({"error": "User not found"}), 401
            
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token has expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401
        except Exception as e:
            return jsonify({"error": f"Authentication failed: {str(e)}"}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

def admin_required(f):
    """Decorator to protect admin-only routes"""
    @wraps(f)
    @token_required
    def decorated(current_user, *args, **kwargs):
        if current_user.get("role") != "admin":
            return jsonify({"error": "Admin access required"}), 403
        
        return f(current_user, *args, **kwargs)
    
    return decorated
