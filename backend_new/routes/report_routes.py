"""
Report Generation Routes
Handles report generation and download
"""

from flask import Blueprint, jsonify, send_file, request
from bson import ObjectId
import json
import csv
import io
from datetime import datetime

from config import scans_col, reports_col
from utils.jwt_auth import token_required

report_bp = Blueprint('report', __name__)

@report_bp.route('/generate/<scan_id>', methods=['POST'])
@token_required
def generate_report(current_user, scan_id):
    """Generate report for a scan"""
    try:
        # Get scan data
        scan = scans_col.find_one({
            "_id": ObjectId(scan_id),
            "user_id": str(current_user["_id"])
        })
        
        if not scan:
            return jsonify({"error": "Scan not found"}), 404
        
        # Create report document
        report_doc = {
            "scan_id": scan_id,
            "user_id": str(current_user["_id"]),
            "generated_at": datetime.utcnow(),
            "app_name": scan["metadata"].get("app_name", "Unknown"),
            "package": scan["metadata"].get("package", "Unknown"),
            "risk_score": scan["risk"]["score"],
            "risk_level": scan["risk"]["level"]
        }
        
        # Check if report already exists
        existing_report = reports_col.find_one({"scan_id": scan_id})
        
        if existing_report:
            report_id = str(existing_report["_id"])
        else:
            result = reports_col.insert_one(report_doc)
            report_id = str(result.inserted_id)
        
        return jsonify({
            "success": True,
            "message": "Report generated",
            "report_id": report_id
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@report_bp.route('/download/<scan_id>', methods=['GET'])
@token_required
def download_report(current_user, scan_id):
    """Download report in specified format"""
    try:
        format_type = request.args.get('format', 'json')
        
        # Get scan data
        scan = scans_col.find_one({
            "_id": ObjectId(scan_id),
            "user_id": str(current_user["_id"])
        })
        
        if not scan:
            return jsonify({"error": "Scan not found"}), 404
        
        # Remove MongoDB ObjectId
        scan["_id"] = str(scan["_id"])
        scan.pop("file_path", None)
        
        if format_type == 'json':
            # JSON format
            output = io.BytesIO()
            output.write(json.dumps(scan, indent=2, default=str).encode('utf-8'))
            output.seek(0)
            
            return send_file(
                output,
                mimetype='application/json',
                as_attachment=True,
                download_name=f"{scan['metadata']['app_name']}_report.json"
            )
        
        elif format_type == 'csv':
            # CSV format (simplified)
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Write headers
            writer.writerow(['Field', 'Value'])
            writer.writerow(['App Name', scan['metadata'].get('app_name', 'N/A')])
            writer.writerow(['Package', scan['metadata'].get('package', 'N/A')])
            writer.writerow(['Risk Score', scan['risk']['score']])
            writer.writerow(['Risk Level', scan['risk']['level']])
            writer.writerow(['Total Permissions', scan['perm_summary']['total']])
            writer.writerow(['Total Trackers', scan['tracker_summary']['total']])
            
            output.seek(0)
            return send_file(
                io.BytesIO(output.getvalue().encode('utf-8')),
                mimetype='text/csv',
                as_attachment=True,
                download_name=f"{scan['metadata']['app_name']}_report.csv"
            )
        
        else:
            return jsonify({"error": "Unsupported format"}), 400
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@report_bp.route('/list', methods=['GET'])
@token_required
def list_reports(current_user):
    """List all reports for current user"""
    try:
        reports = list(reports_col.find(
            {"user_id": str(current_user["_id"])}
        ).sort("generated_at", -1))
        
        for report in reports:
            report["_id"] = str(report["_id"])
        
        return jsonify({
            "success": True,
            "reports": reports
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
