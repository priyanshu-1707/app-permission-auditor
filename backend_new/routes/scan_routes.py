"""
Scan Routes
Handles APK upload and scanning operations
"""

from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
import datetime
from bson import ObjectId

from config import scans_col, UPLOAD_FOLDER, ALLOWED_EXTENSIONS, MAX_FILE_SIZE
from utils.jwt_auth import token_required
from services.apk_analyzer import APKAnalyzer
from services.permission_analyzer import PermissionAnalyzer
from services.tracker_detector import TrackerDetector
from services.risk_calculator import RiskCalculator

scan_bp = Blueprint('scan', __name__)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@scan_bp.route('/upload', methods=['POST'])
@token_required
def upload_apk(current_user):
    """Upload and analyze APK file"""
    
    # Check if file is present
    if 'apk' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['apk']
    
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid file type. Only APK files allowed"}), 400
    
    try:
        # Secure filename
        filename = secure_filename(file.filename)
        timestamp = datetime.datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        unique_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(UPLOAD_FOLDER, unique_filename)
        
        # Check file size
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        if file_size > MAX_FILE_SIZE:
            return jsonify({"error": f"File too large. Max size: {MAX_FILE_SIZE/1024/1024}MB"}), 400
        file.seek(0)
        
        # Save file
        file.save(filepath)
        
        # Analyze APK
        analyzer = APKAnalyzer(filepath)
        analysis_result = analyzer.analyze()
        
        if not analysis_result["success"]:
            os.remove(filepath)
            return jsonify({"error": f"Analysis failed: {analysis_result['error']}"}), 500
        
        analysis_data = analysis_result["data"]
        
        # Analyze permissions
        permissions = analysis_data.get("permissions", [])
        perm_analysis = PermissionAnalyzer.analyze_permissions(permissions)
        perm_recommendations = PermissionAnalyzer.get_permission_recommendations(permissions)
        
        # Detect trackers
        from androguard.core.bytecodes.apk import APK as AndroAPK
        apk_obj = AndroAPK(filepath)
        trackers = TrackerDetector.detect_trackers(apk_obj)
        tracker_analysis = TrackerDetector.analyze_tracker_risk(trackers)
        
        # Calculate risk score
        risk_data = {
            "permissions": perm_analysis,
            "trackers": trackers,
            "manifest_issues": analysis_data.get("manifest", []),
            "certificates": analysis_data.get("certificates", {}),
            "urls": analysis_data.get("urls", []),
            "obfuscation": analysis_data.get("obfuscation", {}),
            "suspicious_strings": analysis_data.get("suspicious_strings", []),
            "native_code": analysis_data.get("native_code", [])
        }
        risk_score = RiskCalculator.calculate_risk_score(risk_data)
        
        # Prepare scan document
        scan_doc = {
            "user_id": str(current_user["_id"]),
            "file_name": filename,
            "file_path": filepath,
            "file_size": file_size,
            "scanned_at": datetime.datetime.utcnow(),
            
            # Metadata
            "metadata": analysis_data.get("metadata", {}),
            
            # Hashes
            "hashes": analysis_data.get("hashes", {}),
            
            # File info
            "file_info": analysis_data.get("file_info", {}),
            
            # Permissions
            "permissions": permissions,
            "perm_summary": {
                "total": perm_analysis["total"],
                "high_permissions": perm_analysis["high_risk"],
                "medium_permissions": perm_analysis["medium_risk"],
                "low_permissions": perm_analysis["low_risk"],
                "categories": perm_analysis["categories"],
                "recommendations": perm_recommendations
            },
            
            # Trackers
            "trackers": trackers,
            "tracker_summary": {
                "total": len(trackers),
                "trackers": trackers,
                "risk_analysis": tracker_analysis
            },
            
            # Components
            "activities": analysis_data.get("activities", []),
            "services": analysis_data.get("services", []),
            "receivers": analysis_data.get("receivers", []),
            "providers": analysis_data.get("providers", []),
            
            # Libraries and URLs
            "libraries": analysis_data.get("libraries", []),
            "urls": analysis_data.get("urls", []),
            
            # Security
            "certificates": analysis_data.get("certificates", {}),
            "manifest_issues": analysis_data.get("manifest", []),
            "suspicious_strings": analysis_data.get("suspicious_strings", []),
            "dex_info": analysis_data.get("dex_info", []),
            "native_code": analysis_data.get("native_code", []),
            "obfuscation": analysis_data.get("obfuscation", {}),
            
            # Risk assessment
            "risk": risk_score
        }
        
        # Save to database
        result = scans_col.insert_one(scan_doc)
        scan_id = str(result.inserted_id)
        
        # Update user scan count
        from config import users_col
        users_col.update_one(
            {"_id": current_user["_id"]},
            {"$inc": {"scan_count": 1}}
        )
        
        # Prepare response
        response = {
            "success": True,
            "message": "APK analyzed successfully",
            "scan_id": scan_id,
            "metadata": scan_doc["metadata"],
            "perm_summary": scan_doc["perm_summary"],
            "tracker_summary": scan_doc["tracker_summary"],
            "risk": risk_score,
            "urls": scan_doc["urls"][:10],  # Limit URLs in response
            "file_info": scan_doc["file_info"]
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        # Clean up file on error
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({"error": f"Upload failed: {str(e)}"}), 500

@scan_bp.route('/history', methods=['GET'])
@token_required
def get_scan_history(current_user):
    """Get user's scan history"""
    try:
        scans = list(scans_col.find(
            {"user_id": str(current_user["_id"])},
            {"file_path": 0}  # Exclude file path from response
        ).sort("scanned_at", -1).limit(50))
        
        # Convert ObjectId to string
        for scan in scans:
            scan["_id"] = str(scan["_id"])
        
        return jsonify({"success": True, "scans": scans}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@scan_bp.route('/<scan_id>', methods=['GET'])
@token_required
def get_scan_details(current_user, scan_id):
    """Get detailed scan results"""
    try:
        scan = scans_col.find_one({
            "_id": ObjectId(scan_id),
            "user_id": str(current_user["_id"])
        })
        
        if not scan:
            return jsonify({"error": "Scan not found"}), 404
        
        scan["_id"] = str(scan["_id"])
        scan.pop("file_path", None)  # Remove file path
        
        return jsonify({"success": True, "scan": scan}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@scan_bp.route('/<scan_id>', methods=['DELETE'])
@token_required
def delete_scan(current_user, scan_id):
    """Delete a scan"""
    try:
        scan = scans_col.find_one({
            "_id": ObjectId(scan_id),
            "user_id": str(current_user["_id"])
        })
        
        if not scan:
            return jsonify({"error": "Scan not found"}), 404
        
        # Delete file
        if os.path.exists(scan["file_path"]):
            os.remove(scan["file_path"])
        
        # Delete from database
        scans_col.delete_one({"_id": ObjectId(scan_id)})
        
        return jsonify({"success": True, "message": "Scan deleted"}), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Demo apps endpoint (no authentication required)
@scan_bp.route('/demo', methods=['GET'])
def get_demo_apps():
    """Get demo apps for testing"""
    demo_apps = [
        {
            "app_name": "Social Media App",
            "package": "com.example.social",
            "risk_score": 8,
            "risk_level": "HIGH",
            "trackers_detected": [
                {"name": "Facebook Analytics", "company": "Meta", "category": "Analytics"},
                {"name": "Google AdMob", "company": "Google", "category": "Advertising"},
                {"name": "AppsFlyer", "company": "AppsFlyer", "category": "Attribution"}
            ],
            "risky_permissions": [
                "android.permission.ACCESS_FINE_LOCATION",
                "android.permission.READ_CONTACTS",
                "android.permission.CAMERA",
                "android.permission.RECORD_AUDIO",
                "android.permission.READ_SMS"
            ],
            "urls_detected": [
                "https://graph.facebook.com",
                "https://analytics.google.com",
                "http://ads.example.com"
            ]
        },
        {
            "app_name": "Weather App",
            "package": "com.example.weather",
            "risk_score": 4,
            "risk_level": "MEDIUM",
            "trackers_detected": [
                {"name": "Google Analytics", "company": "Google", "category": "Analytics"}
            ],
            "risky_permissions": [
                "android.permission.ACCESS_FINE_LOCATION",
                "android.permission.INTERNET"
            ],
            "urls_detected": [
                "https://api.weather.com",
                "https://analytics.google.com"
            ]
        },
        {
            "app_name": "Calculator",
            "package": "com.example.calculator",
            "risk_score": 1,
            "risk_level": "LOW",
            "trackers_detected": [],
            "risky_permissions": [],
            "urls_detected": []
        },
        {
            "app_name": "Gaming App",
            "package": "com.example.game",
            "risk_score": 6,
            "risk_level": "MEDIUM",
            "trackers_detected": [
                {"name": "Unity Ads", "company": "Unity", "category": "Advertising"},
                {"name": "Firebase Analytics", "company": "Google", "category": "Analytics"}
            ],
            "risky_permissions": [
                "android.permission.INTERNET",
                "android.permission.ACCESS_NETWORK_STATE",
                "android.permission.WRITE_EXTERNAL_STORAGE"
            ],
            "urls_detected": [
                "https://unity3d.com",
                "https://firebase.google.com"
            ]
        }
    ]
    
    return jsonify({"success": True, "demo_apps": demo_apps}), 200

@scan_bp.route('/demo/<int:demo_id>', methods=['GET'])
def get_demo_app(demo_id):
    """Get specific demo app"""
    demo_apps = get_demo_apps().json["demo_apps"]
    
    if demo_id < 0 or demo_id >= len(demo_apps):
        return jsonify({"error": "Demo app not found"}), 404
    
    return jsonify({"success": True, "demo_app": demo_apps[demo_id]}), 200
