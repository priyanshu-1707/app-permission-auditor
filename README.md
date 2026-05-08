# App Permission Auditor

> A comprehensive Android APK security analysis and permission auditing system with real-time tracking of app behaviors, permissions, and potential security risks.

## 📋 Overview

App Permission Auditor is a full-stack web application designed to analyze Android APK files for security vulnerabilities, excessive permissions, and potential malware threats. It combines static analysis with VirusTotal integration and includes advanced file inspection capabilities.

## ✨ Key Features

- **APK Analysis**: Detailed extraction and analysis of Android application metadata
- **Permission Risk Assessment**: Evaluate dangerous and risky permissions with severity scoring
- **Malware Detection**: Integration with VirusTotal for comprehensive threat detection
- **Tracker Detection**: Identify analytics and tracking libraries in Android apps
- **Risk Scoring**: Multi-factor risk calculation based on permissions, trackers, and file inspection
- **File Inspector**: Metadata extraction, hash generation (MD5, SHA1, SHA256), fuzzy hashing
- **Scan History**: Complete audit trail of all analyzed APK files
- **User Authentication**: JWT-based secure authentication with role-based access control
- **Admin Dashboard**: Comprehensive analytics and reporting tools
- **Report Generation**: Detailed security reports with actionable recommendations

## 🏗️ Architecture

```
Frontend (HTML5/CSS3/Vanilla JS)
     ↓
REST API (Flask 3.0.0)
     ↓
MongoDB (Document Database)
     
Services:
- APK Analyzer (Androguard)
- Permission Risk Analyzer
- Tracker Detector
- Risk Score Calculator
- File Inspector
```

### Tech Stack

**Backend:**
- Flask 3.0.0 - Web framework
- PyMongo - MongoDB driver
- Androguard 3.3.5 - APK analysis
- PyJWT - Authentication
- Bcrypt - Password hashing
- python-magic - File type detection
- pdfplumber - PDF analysis
- VirusTotal API - Threat intelligence

**Frontend:**
- HTML5 - Structure
- CSS3 (Tailwind) - Styling
- Vanilla JavaScript - Interactivity
- localStorage - Client session management

**Database:**
- MongoDB - Primary data store
- 5 Collections: users, scans, reports, trackers_col, inspections_col

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- MongoDB (running locally on port 27017)
- Git
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/app-permission-auditor.git
   cd app-permission-auditor
   ```

2. **Set up Python virtual environment**
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Create .env file in backend directory
   cat > .env << EOF
   VIRUSTOTAL_API_KEY=your_api_key_here
   FLASK_ENV=development
   DEBUG=True
   EOF
   ```

5. **Start MongoDB**
   ```bash
   # macOS with Homebrew
   brew services start mongodb-community
   
   # Or run directly
   mongod --config /usr/local/etc/mongod.conf
   ```

6. **Create admin user**
   ```bash
   python create_admin.py
   # Follow prompts to create admin account
   ```

7. **Start Flask backend**
   ```bash
   python app.py
   # Backend running on http://localhost:5000
   ```

8. **Start frontend** (in new terminal)
   ```bash
   cd ..
   python3 -m http.server 8080
   # Frontend running on http://localhost:8080
   ```

9. **Access application**
   - Open http://localhost:8080 in your browser
   - Login with admin credentials created in step 6

## 📖 Usage

### Analyzing an APK File

1. Navigate to the **Scan APK** module
2. Upload an Android APK file (max 100MB)
3. Wait for analysis to complete
4. Review:
   - **Permissions**: List of all dangerous permissions
   - **Trackers**: Detected analytics and tracking libraries
   - **Risk Score**: Overall security risk assessment
   - **Detailed Report**: Comprehensive analysis with recommendations

### File Inspector

1. Navigate to **File Inspector** module
2. Select a file from your scan history
3. View:
   - **Metadata**: File type, size, creation date
   - **Hashes**: MD5, SHA1, SHA256 for integrity verification
   - **Risk Assessment**: Custom risk scoring
   - **VirusTotal Results**: Malware detection results
   - **Fuzzy Hash**: Similarity to known malicious files

### Generating Reports

1. Complete APK analysis
2. Navigate to **Generate Report** module
3. Select scan and customize report options
4. Download as PDF or view in browser
5. Share with stakeholders for remediation actions

## 🔐 Security Features

- **JWT Authentication**: Secure stateless token-based authentication
- **Password Hashing**: Bcrypt with salt for secure password storage
- **Role-Based Access Control**: Admin, user, and guest roles
- **Input Validation**: All inputs sanitized and validated
- **CORS Protection**: Cross-Origin Resource Sharing policies configured
- **SQL Injection Protection**: MongoDB parameterized queries
- **XSS Protection**: HTML escaping and Content Security Policy headers
- **Audit Logging**: All scans and reports logged with timestamps

## 📊 API Endpoints

### Authentication (6 endpoints)
- POST `/api/auth/signup` - User registration
- POST `/api/auth/login` - User login
- GET `/api/auth/profile` - Get user profile
- PUT `/api/auth/profile` - Update profile
- POST `/api/auth/logout` - User logout
- POST `/api/auth/refresh` - Refresh JWT token

### APK Scanning (8 endpoints)
- POST `/api/scan/upload` - Upload and analyze APK
- GET `/api/scan/history` - Get scan history
- GET `/api/scan/<id>` - Get specific scan details
- DELETE `/api/scan/<id>` - Delete scan record
- POST `/api/scan/batch-analyze` - Batch process multiple APKs
- GET `/api/scan/search` - Search scans
- POST `/api/scan/export` - Export scan data
- GET `/api/scan/stats` - Get scanning statistics

### Reporting (10 endpoints)
- POST `/api/report/generate` - Generate new report
- GET `/api/report/history` - Get report history
- GET `/api/report/<id>` - Get specific report
- DELETE `/api/report/<id>` - Delete report
- POST `/api/report/export` - Export report as PDF
- POST `/api/report/share` - Share report with users
- GET `/api/report/templates` - Get report templates
- POST `/api/report/schedule` - Schedule automated reports

### File Inspector (6 endpoints)
- POST `/api/inspector/analyze/<scan_id>` - Analyze file metadata
- GET `/api/inspector/history` - Get inspection history
- GET `/api/inspector/<id>` - Get inspection details
- DELETE `/api/inspector/<id>` - Delete inspection
- POST `/api/inspector/compare` - Compare file hashes
- POST `/api/inspector/bulk-import` - Batch analyze files

### Admin (12 endpoints)
- GET `/api/admin/users` - List all users
- DELETE `/api/admin/users/<id>` - Remove user
- PUT `/api/admin/users/<id>` - Update user role
- GET `/api/admin/statistics` - System statistics
- GET `/api/admin/logs` - Access logs
- POST `/api/admin/settings` - Update system settings

### Tracker Management (6 endpoints)
- GET `/api/tracker/list` - List known trackers
- POST `/api/tracker/add` - Add new tracker
- PUT `/api/tracker/<id>` - Update tracker info
- DELETE `/api/tracker/<id>` - Remove tracker
- GET `/api/tracker/scan/<scan_id>` - Trackers in specific scan
- POST `/api/tracker/update-db` - Update tracker database

## 🗄️ Database Schema

### Collections

**users**
```javascript
{
  _id: ObjectId,
  username: String,
  email: String,
  password_hash: String,
  role: String, // 'admin', 'user'
  created_at: Date,
  last_login: Date,
  is_active: Boolean
}
```

**scans**
```javascript
{
  _id: ObjectId,
  user_id: ObjectId,
  filename: String,
  file_hash: String,
  upload_date: Date,
  analysis_complete: Boolean,
  apk_data: {...},
  permissions_found: Array,
  trackers_found: Array,
  original_filename: String
}
```

**reports**
```javascript
{
  _id: ObjectId,
  user_id: ObjectId,
  scan_id: ObjectId,
  created_at: Date,
  report_type: String,
  findings: Array,
  recommendations: Array,
  risk_level: String, // 'critical', 'high', 'medium', 'low'
  generated_format: String // 'pdf', 'html'
}
```

**trackers_col**
```javascript
{
  _id: ObjectId,
  name: String,
  package: String,
  category: String,
  description: String,
  risk_level: String,
  last_updated: Date
}
```

**inspections_col**
```javascript
{
  _id: ObjectId,
  user_id: ObjectId,
  scan_id: ObjectId,
  file_metadata: {...},
  hashes: {md5, sha1, sha256, fuzzy},
  virustotal_results: {...},
  custom_risk_score: Number,
  inspection_date: Date
}
```

## 📝 Configuration

### Environment Variables

Create `.env` file in `backend/` directory:

```
# VirusTotal API Configuration
VIRUSTOTAL_API_KEY=your_virustotal_api_key

# Flask Configuration
FLASK_ENV=development
DEBUG=True
SECRET_KEY=your_secret_key_here

# MongoDB Configuration
MONGO_URI=mongodb://localhost:27017
MONGO_DB_NAME=app_auditor

# JWT Configuration
JWT_SECRET_KEY=your_jwt_secret_key
JWT_EXPIRATION_HOURS=24

# File Upload Configuration
MAX_FILE_SIZE=104857600  # 100MB
UPLOAD_FOLDER=./uploads
ALLOWED_EXTENSIONS=apk,zip,exe,pdf,doc,docx

# CORS Configuration
CORS_ORIGINS=http://localhost:8080,http://localhost:5000
```

## 🧪 Testing

### Run Unit Tests
```bash
cd backend
python -m pytest tests/
```

### Test APK Analysis
```bash
curl -X POST -F "file=@sample.apk" http://localhost:5000/api/scan/upload
```

### Test File Inspector
```bash
curl -X POST http://localhost:5000/api/inspector/analyze/\<scan_id\>
```

## 📚 Documentation

- [SETUP.txt](SETUP.txt) - Detailed setup instructions
- [DEMO_DATA_AND_APK_UPLOAD_GUIDE.md](DEMO_DATA_AND_APK_UPLOAD_GUIDE.md) - Testing guide
- [RUNNABLE_SETUP_GUIDE.md](RUNNABLE_SETUP_GUIDE.md) - Quick start guide
- [MAJOR_PROJECT_REPORT_FINAL.md](MAJOR_PROJECT_REPORT_FINAL.md) - Complete documentation
- [GITHUB_DEPLOYMENT_GUIDE.md](GITHUB_DEPLOYMENT_GUIDE.md) - Deployment instructions

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋 Support

- **Issues**: GitHub Issues for bug reports and feature requests
- **Discussions**: GitHub Discussions for Q&A
- **Documentation**: Refer to the documentation files in the project

## 🎯 Roadmap

- [ ] Machine learning-based permission risk prediction
- [ ] Real-time APK monitoring and threat detection
- [ ] Integration with additional threat intelligence APIs
- [ ] Docker containerization for easy deployment
- [ ] Kubernetes orchestration support
- [ ] Web-based APK signing and modification tools
- [ ] Integration with CI/CD pipelines
- [ ] Mobile app version (React Native)
- [ ] Advanced analytics dashboard
- [ ] Automated remediation suggestions

## 👥 Credits

Developed as a comprehensive security analysis tool for Android applications.

## 📞 Contact

For questions or support, please open an issue on GitHub or contact the development team.

---

**Last Updated**: 2024
**Python Version**: 3.8+
**Status**: Active Development
