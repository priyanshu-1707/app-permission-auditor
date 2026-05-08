"""
Configuration Module
Handles database connections and environment variables
"""
import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "apk_auditor")

# Initialize MongoDB client
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    client.server_info()  # Test connection
    db = client[DB_NAME]
    print(f"✅ MongoDB connected: {DB_NAME}")
except Exception as e:
    print(f"❌ MongoDB connection failed: {e}")
    db = None

# Collections
users_col = db.users if db is not None else None
scans_col = db.scans if db is not None else None
reports_col = db.reports if db is not None else None
trackers_col = db.trackers if db is not None else None
inspections_col = db.inspections if db is not None else None
logs_col = db.logs if db is not None else None

# JWT Configuration
JWT_SECRET = os.getenv("JWT_SECRET", "apk_auditor_secret_key_mca_2024_secure_token")
JWT_EXPIRY_HOURS = int(os.getenv("JWT_EXPIRY_HOURS", 24))

# Upload Configuration
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", 104857600))  # 100MB
ALLOWED_EXTENSIONS = set(os.getenv("ALLOWED_EXTENSIONS", "apk,xapk,apks").split(","))

# Security Configuration
RATE_LIMIT = os.getenv("RATE_LIMIT", "100 per hour")
ENABLE_CORS = os.getenv("ENABLE_CORS", "True") == "True"

# External APIs
VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY", "")
EXODUS_PRIVACY_API = os.getenv("EXODUS_PRIVACY_API", "https://reports.exodus-privacy.eu.org/api")

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
