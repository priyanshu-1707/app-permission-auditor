"""
Admin Routes
Admin-only endpoints for system management
"""

from flask import Blueprint, jsonify, request
from datetime import datetime, timedelta
from bson import ObjectId

from config import users_col, scans_col, trackers_col, logs_col
from utils.jwt_auth import admin_required

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/stats', methods=['GET'])
@admin_required
def get_admin_stats(current_user):
    """Get system-wide statistics"""
    try:
        # User statistics
        total_users = users_col.count_documents({})
        admin_users = users_col.count_documents({"role": "admin"})
        
        # Scan statistics
        total_scans = scans_col.count_documents({})
        high_risk_scans = scans_col.count_documents({"risk.level": "HIGH"})
        medium_risk_scans = scans_col.count_documents({"risk.level": "MEDIUM"})
        low_risk_scans = scans_col.count_documents({"risk.level": "LOW"})
        
        # Recent activity
        last_24h = datetime.utcnow() - timedelta(hours=24)
        scans_24h = scans_col.count_documents({"scanned_at": {"$gte": last_24h}})
        
        # Top users by scan count
        top_users = list(users_col.find(
            {},
            {"name": 1, "email": 1, "scan_count": 1}
        ).sort("scan_count", -1).limit(5))
        
        for user in top_users:
            user["_id"] = str(user["_id"])
        
        return jsonify({
            "success": True,
            "stats": {
                "users": {
                    "total": total_users,
                    "admins": admin_users,
                    "regular": total_users - admin_users
                },
                "scans": {
                    "total": total_scans,
                    "high_risk": high_risk_scans,
                    "medium_risk": medium_risk_scans,
                    "low_risk": low_risk_scans,
                    "last_24h": scans_24h
                },
                "top_users": top_users
            }
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/users', methods=['GET'])
@admin_required
def get_all_users(current_user):
    """Get all users"""
    try:
        users = list(users_col.find(
            {},
            {"password": 0}  # Exclude password
        ).sort("created_at", -1))
        
        for user in users:
            user["_id"] = str(user["_id"])
        
        return jsonify({
            "success": True,
            "users": users
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/users/<user_id>', methods=['DELETE'])
@admin_required
def delete_user(current_user, user_id):
    """Delete a user"""
    try:
        # Prevent self-deletion
        if str(current_user["_id"]) == user_id:
            return jsonify({"error": "Cannot delete your own account"}), 400
        
        # Delete user's scans
        scans_col.delete_many({"user_id": user_id})
        
        # Delete user
        result = users_col.delete_one({"_id": ObjectId(user_id)})
        
        if result.deleted_count == 0:
            return jsonify({"error": "User not found"}), 404
        
        return jsonify({
            "success": True,
            "message": "User deleted successfully"
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/scans', methods=['GET'])
@admin_required
def get_all_scans(current_user):
    """Get all scans (admin view)"""
    try:
        limit = int(request.args.get('limit', 50))
        
        scans = list(scans_col.find(
            {},
            {"file_path": 0}
        ).sort("scanned_at", -1).limit(limit))
        
        for scan in scans:
            scan["_id"] = str(scan["_id"])
        
        return jsonify({
            "success": True,
            "scans": scans
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/tracker/add', methods=['POST'])
@admin_required
def add_tracker(current_user):
    """Add new tracker to database"""
    try:
        data = request.get_json()
        
        required_fields = ['name', 'package', 'company', 'category']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing field: {field}"}), 400
        
        tracker_doc = {
            "name": data['name'],
            "package": data['package'],
            "company": data['company'],
            "category": data['category'],
            "website": data.get('website', ''),
            "privacy_score": data.get('privacy_score', 5),
            "added_by": str(current_user["_id"]),
            "added_at": datetime.utcnow()
        }
        
        result = trackers_col.insert_one(tracker_doc)
        
        return jsonify({
            "success": True,
            "message": "Tracker added successfully",
            "tracker_id": str(result.inserted_id)
        }), 201
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/logs', methods=['GET'])
@admin_required
def get_logs(current_user):
    """Get system logs"""
    try:
        limit = int(request.args.get('limit', 100))
        
        if logs_col:
            logs = list(logs_col.find().sort("timestamp", -1).limit(limit))
            for log in logs:
                log["_id"] = str(log["_id"])
        else:
            logs = []
        
        return jsonify({
            "success": True,
            "logs": logs
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
