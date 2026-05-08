# App Permission Auditor - Enhanced Backend

## 🛡️ Security-Focused APK Analysis Platform

A comprehensive Flask-based backend for analyzing Android APK files with advanced security tools and privacy assessment.

## 🚀 Features

### Core Analysis
- **APK Parsing**: Complete APK structure analysis using Androguard
- **Permission Analysis**: Risk scoring for 50+ Android permissions
- **Tracker Detection**: Identifies 30+ tracking SDKs and analytics libraries
- **Risk Calculation**: Multi-factor risk scoring (0-10 scale)
- **Certificate Analysis**: X.509 certificate validation and inspection
- **Code Analysis**: Obfuscation detection, suspicious string extraction
- **Network Analysis**: URL extraction and HTTP/HTTPS detection

### Security Tools
- **File Hashing**: MD5, SHA1, SHA256, SSDeep fuzzy hashing
- **Magic Bytes**: File type verification using python-magic
- **Manifest Analysis**: Security issue detection (debuggable, cleartext traffic, etc.)
- **Native Code Detection**: JNI library identification
- **DEX Analysis**: Dalvik bytecode inspection

### API Features
- **JWT Authentication**: Secure token-based auth
- **Rate Limiting**: Protection against abuse
- **CORS Support**: Configurable cross-origin requests
- **Role-Based Access**: User and admin roles
- **Report Generation**: JSON, CSV export formats

## 📋 Requirements

- Python 3.8+
- MongoDB 4.0+
- 2GB RAM minimum
- 10GB disk space for APK storage

## 🔧 Installation

### 1. Clone and Setup

```bash
cd backend_new
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Edit `.env` file:

```env
MONGO_URI=mongodb://localhost:27017/
DB_NAME=apk_auditor
JWT_SECRET=your_secret_key_here
FLASK_ENV=development
```

### 4. Start MongoDB

```bash
# macOS
brew services start mongodb-community

# Linux
sudo systemctl start mongodb

# Windows
net start MongoDB
```

### 5. Run Server

```bash
python app.py
```

Server will start at: `http://localhost:5001`

## 📚 API Documentation

### Authentication

#### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "secure123"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "secure123"
}
```

Response:
```json
{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "role": "user"
  }
}
```

### APK Scanning

#### Upload APK
```http
POST /api/scan/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

apk: <file>
```

Response:
```json
{
  "success": true,
  "scan_id": "507f1f77bcf86cd799439011",
  "metadata": {
    "app_name": "Example App",
    "package": "com.example.app",
    "version_name": "1.0.0"
  },
  "perm_summary": {
    "total": 15,
    "high_permissions": [...],
    "medium_permissions": [...],
    "low_permissions": [...]
  },
  "tracker_summary": {
    "total": 3,
    "trackers": [...]
  },
  "risk": {
    "score": 6.5,
    "level": "MEDIUM",
    "recommendation": "..."
  }
}
```

#### Get Scan History
```http
GET /api/scan/history
Authorization: Bearer <token>
```

#### Get Scan Details
```http
GET /api/scan/<scan_id>
Authorization: Bearer <token>
```

#### Delete Scan
```http
DELETE /api/scan/<scan_id>
Authorization: Bearer <token>
```

### Reports

#### Generate Report
```http
POST /api/report/generate/<scan_id>
Authorization: Bearer <token>
```

#### Download Report
```http
GET /api/report/download/<scan_id>?format=json
Authorization: Bearer <token>
```

Supported formats: `json`, `csv`

### Dashboard

#### Get Statistics
```http
GET /api/dashboard/stats
Authorization: Bearer <token>
```

### Admin (Admin Role Required)

#### Get System Stats
```http
GET /api/admin/stats
Authorization: Bearer <token>
```

#### Get All Users
```http
GET /api/admin/users
Authorization: Bearer <token>
```

#### Delete User
```http
DELETE /api/admin/users/<user_id>
Authorization: Bearer <token>
```

#### Add Tracker
```http
POST /api/admin/tracker/add
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Custom Tracker",
  "package": "com.example.tracker",
  "company": "Example Inc",
  "category": "Analytics",
  "privacy_score": 7
}
```

## 🔐 Security Features

### Permission Risk Scoring

Permissions are categorized into three risk levels:

- **HIGH (7-10)**: Location, contacts, SMS, camera, microphone
- **MEDIUM (4-6)**: Storage, network state, Bluetooth
- **LOW (1-3)**: Internet, vibrate, wake lock

### Tracker Detection

Detects 30+ tracking SDKs including:
- Google Analytics, Firebase
- Facebook Analytics, Facebook Ads
- AdMob, AppLovin, Unity Ads
- AppsFlyer, Adjust, Branch
- Crashlytics, Sentry, Bugsnag

### Risk Calculation

Multi-factor risk score based on:
- Permissions (30% weight)
- Trackers (25% weight)
- Manifest issues (15% weight)
- Certificates (10% weight)
- Code analysis (10% weight)
- Network connections (10% weight)

## 📊 Database Schema

### Users Collection
```javascript
{
  "_id": ObjectId,
  "name": String,
  "email": String,
  "password": Binary (bcrypt hash),
  "role": String ("user" | "admin"),
  "created_at": DateTime,
  "last_login": DateTime,
  "scan_count": Number
}
```

### Scans Collection
```javascript
{
  "_id": ObjectId,
  "user_id": String,
  "file_name": String,
  "file_path": String,
  "file_size": Number,
  "scanned_at": DateTime,
  "metadata": {...},
  "hashes": {...},
  "permissions": [...],
  "perm_summary": {...},
  "trackers": [...],
  "tracker_summary": {...},
  "risk": {...}
}
```

## 🧪 Testing

### Default Admin Account
```
Email: admin@apkauditor.com
Password: admin123
```

### Demo Apps
Access demo apps without authentication:
```http
GET /api/scan/demo
```

## 🛠️ Development

### Project Structure
```
backend_new/
├── app.py                 # Main Flask application
├── config.py              # Configuration and DB setup
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── routes/
│   ├── auth_routes.py     # Authentication endpoints
│   ├── scan_routes.py     # APK scanning endpoints
│   ├── report_routes.py   # Report generation
│   ├── admin_routes.py    # Admin endpoints
│   ├── inspector_routes.py # File inspection
│   └── dashboard_routes.py # Statistics
├── services/
│   ├── apk_analyzer.py    # APK analysis engine
│   ├── permission_analyzer.py # Permission risk scoring
│   ├── tracker_detector.py    # Tracker detection
│   └── risk_calculator.py     # Risk score calculation
└── utils/
    └── jwt_auth.py        # JWT authentication
```

### Adding New Trackers

Edit `services/tracker_detector.py` and add to `TRACKER_DATABASE`:

```python
"com.newtracker.sdk": {
    "name": "New Tracker",
    "company": "Company Name",
    "category": "Analytics",
    "website": "https://example.com",
    "privacy_score": 6
}
```

### Adding New Permissions

Edit `services/permission_analyzer.py` and add to `PERMISSION_RISKS`:

```python
"NEW_PERMISSION": {
    "risk": "HIGH",
    "score": 8,
    "category": "Privacy",
    "description": "Permission description",
    "privacy_impact": "Impact explanation"
}
```

## 🐛 Troubleshooting

### MongoDB Connection Failed
```bash
# Check if MongoDB is running
brew services list | grep mongodb  # macOS
sudo systemctl status mongodb      # Linux
```

### Port Already in Use
Change port in `app.py`:
```python
app.run(debug=True, host="0.0.0.0", port=5002)
```

### Androguard Import Error
```bash
pip uninstall androguard
pip install androguard==3.3.5
```

## 📝 License

MCA Major Project - Educational Use

## 👥 Team

- Riddhi
- Shreya
- Riya
- Priyanshu

## 🔗 Related

- Frontend: `../index.html`
- API Client: `../js/api.js`
- Documentation: `../SETUP.txt`
