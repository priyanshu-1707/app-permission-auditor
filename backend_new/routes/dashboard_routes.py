"""
Dashboard Routes
Provides statistics and overview data
"""

from flask import Blueprint, jsonify
from datetime import datetime, timedelta
from config import scans_col, users_col
from utils.jwt_auth import token_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/stats', methods=['GET'])
@token_required
def get_dashboard_stats(current_user):
    """Get dashboard statistics for current user"""
    try:
        user_id = str(current_user["_id"])
        
        # Get total scans
        total_scans = scans_col.count_documents({"user_id": user_id})
        
        # Get scans from last 30 days
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        recent_scans = scans_col.count_documents({
            "user_id": user_id,
            "scanned_at": {"$gte": thirty_days_ago}
        })
        
        # Get risk distribution
        high_risk = scans_col.count_documents({
            "user_id": user_id,
            "risk.level": "HIGH"
        })
        medium_risk = scans_col.count_documents({
            "user_id": user_id,
            "risk.level": "MEDIUM"
        })
        low_risk = scans_col.count_documents({
            "user_id": user_id,
            "risk.level": "LOW"
        })
        
        # Get recent scans
        recent_scan_list = list(scans_col.find(
            {"user_id": user_id},
            {"metadata": 1, "risk": 1, "scanned_at": 1, "tracker_summary": 1}
        ).sort("scanned_at", -1).limit(5))
        
        for scan in recent_scan_list:
            scan["_id"] = str(scan["_id"])
        
        return jsonify({
            "success": True,
            "stats": {
                "total_scans": total_scans,
                "recent_scans": recent_scans,
                "high_risk_apps": high_risk,
                "medium_risk_apps": medium_risk,
                "low_risk_apps": low_risk,
                "risk_distribution": {
                    "high": high_risk,
                    "medium": medium_risk,
                    "low": low_risk
                }
            },
            "recent_scans": recent_scan_list
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
