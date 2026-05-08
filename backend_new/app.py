"""
App Permission Auditor - Flask Backend
MCA Major Project with Enhanced Security
Run: python app.py
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import os
import bcrypt
import datetime
from werkzeug.middleware.proxy_fix import ProxyFix

# Import routes
from routes.auth_routes import auth_bp
from routes.scan_routes import scan_bp
from routes.report_routes import report_bp
from routes.admin_routes import admin_bp
from routes.inspector_routes import inspector_bp
from routes.dashboard_routes import dashboard_bp

# Import config
from config import users_col, ENABLE_CORS, RATE_LIMIT

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "apk_auditor_secret_key_mca_2024")
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)

# CORS Configuration
if ENABLE_CORS:
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })

# Rate Limiting
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=[RATE_LIMIT],
    storage_uri="memory://"
)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(scan_bp, url_prefix="/api/scan")
app.register_blueprint(report_bp, url_prefix="/api/report")
app.register_blueprint(admin_bp, url_prefix="/api/admin")
app.register_blueprint(inspector_bp, url_prefix="/api/inspector")
app.register_blueprint(dashboard_bp, url_prefix="/api/dashboard")

# Ensure upload folder exists
os.makedirs("uploads", exist_ok=True)

# Create default admin user
def create_default_admin():
    """Create default admin user if not already present"""
    if users_col is None:
        print("⚠️  MongoDB not connected, skipping admin creation")
        return
    
    email = "admin@apkauditor.com"
    if not users_col.find_one({"email": email}):
        hashed = bcrypt.hashpw("admin123".encode("utf-8"), bcrypt.gensalt())
        users_col.insert_one({
            "name": "Admin",
            "email": email,
            "password": hashed,
            "role": "admin",
            "created_at": datetime.datetime.utcnow(),
            "scan_count": 0,
            "last_login": None
        })
        print("✅ Default admin user created")
        print("   Email: admin@apkauditor.com")
        print("   Password: admin123")
    else:
        print("✅ Admin user already exists")

# Root endpoint
@app.route("/")
def home():
    return jsonify({
        "message": "App Permission Auditor API",
        "version": "2.0.0",
        "status": "online",
        "modules": [
            "auth", "scan", "report", "admin", 
            "inspector", "dashboard"
        ]
    })

# Health check endpoint
@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "database": "connected" if users_col else "disconnected"
    })

# Status endpoint
@app.route("/api/status")
def status():
    return jsonify({
        "status": "online",
        "modules": {
            "auth": "active",
            "scan": "active",
            "report": "active",
            "admin": "active",
            "inspector": "active",
            "dashboard": "active"
        },
        "database": "MongoDB",
        "security": {
            "rate_limiting": "enabled",
            "cors": "enabled" if ENABLE_CORS else "disabled",
            "jwt_auth": "enabled"
        }
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

@app.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({"error": "Rate limit exceeded. Please try again later."}), 429

# Main entry point
if __name__ == "__main__":
    print("=" * 60)
    print("  🛡️  App Permission Auditor - Enhanced Security Backend")
    print("=" * 60)
    create_default_admin()
    print("=" * 60)
    print("  🚀 Server running at: http://localhost:5001")
    print("  📚 API Docs: http://localhost:5001/api/status")
    print("=" * 60)
    app.run(debug=True, host="0.0.0.0", port=5001)
