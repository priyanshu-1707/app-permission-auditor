"""
File Inspector Routes
Advanced file analysis and comparison
"""

from flask import Blueprint, jsonify, request
from bson import ObjectId
from datetime import datetime
import hashlib

from config import scans_col, inspections_col
from utils.jwt_auth import token_required

inspector_bp = Blueprint('inspector', __name__)

@inspector_bp.route('/analyze/<scan_id>', methods=['POST'])
@token_required
def analyze_file(current_user, scan_id):
    """Perform deep file inspection"""
    try:
        # Get scan data
        scan = scans_col.find_one({
            "_id": ObjectId(scan_id),
            "user_id": str(current_user["_id"])
        })
        
        if not scan:
            return jsonify({"error": "Scan not found"}), 404
        
        # Create inspection record
        inspection_doc = {
            "scan_id": scan_id,
            "user_id": str(current_user["_id"]),
            "inspected_at": datetime.utcnow(),
            "file_name": scan["file_name"],
            "hashes": scan.get("hashes", {}),
            "file_info": scan.get("file_info", {}),
            "security_analysis": {
                "obfuscation": scan.get("obfuscation", {}),
                "suspicious_strings": scan.get("suspicious_strings", []),
                "native_code": scan.get("native_code", []),
                "manifest_issues": scan.get("manifest_issues", [])
            },
            "virustotal_checked": False
        }
        
        result = inspections_col.insert_one(inspection_doc)
        
        return jsonify({
            "success": True,
            "message": "File inspection completed",
            "inspection_id": str(result.inserted_id),
            "data": inspection_doc
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@inspector_bp.route('/history', methods=['GET'])
@token_required
def get_inspection_history(current_user):
    """Get inspection history"""
    try:
        limit = int(request.args.get('limit', 20))
        
        inspections = list(inspections_col.find(
            {"user_id": str(current_user["_id"])}
        ).sort("inspected_at", -1).limit(limit))
        
        for inspection in inspections:
            inspection["_id"] = str(inspection["_id"])
        
        return jsonify({
            "success": True,
            "inspections": inspections
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@inspector_bp.route('/<inspection_id>', methods=['GET'])
@token_required
def get_inspection(current_user, inspection_id):
    """Get specific inspection details"""
    try:
        inspection = inspections_col.find_one({
            "_id": ObjectId(inspection_id),
            "user_id": str(current_user["_id"])
        })
        
        if not inspection:
            return jsonify({"error": "Inspection not found"}), 404
        
        inspection["_id"] = str(inspection["_id"])
        
        return jsonify({
            "success": True,
            "inspection": inspection
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@inspector_bp.route('/<inspection_id>', methods=['DELETE'])
@token_required
def delete_inspection(current_user, inspection_id):
    """Delete an inspection"""
    try:
        result = inspections_col.delete_one({
            "_id": ObjectId(inspection_id),
            "user_id": str(current_user["_id"])
        })
        
        if result.deleted_count == 0:
            return jsonify({"error": "Inspection not found"}), 404
        
        return jsonify({
            "success": True,
            "message": "Inspection deleted"
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@inspector_bp.route('/compare', methods=['POST'])
@token_required
def compare_files(current_user):
    """Compare two inspections"""
    try:
        data = request.get_json()
        
        inspect_id_1 = data.get('inspect_id_1')
        inspect_id_2 = data.get('inspect_id_2')
        
        if not inspect_id_1 or not inspect_id_2:
            return jsonify({"error": "Two inspection IDs required"}), 400
        
        # Get both inspections
        inspection1 = inspections_col.find_one({
            "_id": ObjectId(inspect_id_1),
            "user_id": str(current_user["_id"])
        })
        
        inspection2 = inspections_col.find_one({
            "_id": ObjectId(inspect_id_2),
            "user_id": str(current_user["_id"])
        })
        
        if not inspection1 or not inspection2:
            return jsonify({"error": "One or both inspections not found"}), 404
        
        # Compare hashes
        hash_match = inspection1["hashes"] == inspection2["hashes"]
        
        # Compare file sizes
        size1 = inspection1["file_info"].get("size", 0)
        size2 = inspection2["file_info"].get("size", 0)
        size_diff = abs(size1 - size2)
        
        comparison = {
            "file1": inspection1["file_name"],
            "file2": inspection2["file_name"],
            "identical_hashes": hash_match,
            "size_difference": size_diff,
            "similarity_score": 100 if hash_match else 0
        }
        
        return jsonify({
            "success": True,
            "comparison": comparison
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
