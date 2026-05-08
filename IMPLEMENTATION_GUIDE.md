# App Permission Auditor - Complete Implementation Guide

## 📋 Overview

This document provides a comprehensive guide for the rebuilt App Permission Auditor with enhanced security features and Tailwind CSS v3 frontend.

## 🎯 What Was Done

### 1. Backend Reconstruction (`backend_new/`)

#### ✅ Core Framework
- **Flask 3.0.0** with enhanced security
- **Rate Limiting** using flask-limiter
- **CORS** configuration for frontend integration
- **JWT Authentication** with role-based access control
- **MongoDB** integration with proper error handling

#### ✅ Security Tools Integration
- **Androguard 3.3.5**: APK parsing and analysis
- **python-magic**: File type verification
- **ssdeep**: Fuzzy hashing for similarity detection
- **cryptography**: Certificate analysis
- **bcrypt**: Password hashing
- **PyJWT**: Token management

#### ✅ Analysis Services

**APK Analyzer** (`services/apk_analyzer.py`):
- Metadata extraction (app name, package, version, SDK levels)
- File hashing (MD5, SHA1, SHA256, SSDeep)
- Permission extraction
- Component analysis (activities, services, receivers, providers)
- Library detection (native .so files)
- URL extraction with regex
- Certificate information
- Manifest security analysis
- DEX file analysis
- Obfuscation detection
- Suspicious string detection

**Permission Analyzer** (`services/permission_analyzer.py`):
- 50+ Android permissions with risk scores
- Three-tier risk classification (HIGH/MEDIUM/LOW)
- Category-based grouping
- Privacy impact assessment
- Automated recommendations

**Tracker Detector** (`services/tracker_detector.py`):
- 30+ tracking SDK signatures
- Categories: Analytics, Advertising, Crash Reporting, Location, Social Media, Payment, Push Notifications, Attribution
- Privacy score per tracker
- Risk level calculation
- Company and website information

**Risk Calculator** (`services/risk_calculator.py`):
- Multi-factor risk scoring (0-10 scale)
- Weighted components:
  - Permissions: 30%
  - Trackers: 25%
  - Manifest issues: 15%
  - Certificates: 10%
  - Code analysis: 10%
  - Network: 10%
- Detailed recommendations
- Component-level breakdown

#### ✅ API Routes

**Authentication** (`routes/auth_routes.py`):
- POST `/api/auth/register` - User registration
- POST `/api/auth/login` - User login
- GET `/api/auth/me` - Get current user
- PUT `/api/auth/update-profile` - Update profile

**Scanning** (`routes/scan_routes.py`):
- POST `/api/scan/upload` - Upload and analyze APK
- GET `/api/scan/history` - Get scan history
- GET `/api/scan/<scan_id>` - Get scan details
- DELETE `/api/scan/<scan_id>` - Delete scan
- GET `/api/scan/demo` - Get demo apps (no auth)
- GET `/api/scan/demo/<id>` - Get specific demo app

**Reports** (`routes/report_routes.py`):
- POST `/api/report/generate/<scan_id>` - Generate report
- GET `/api/report/download/<scan_id>?format=json|csv` - Download report
- GET `/api/report/list` - List all reports

**Dashboard** (`routes/dashboard_routes.py`):
- GET `/api/dashboard/stats` - Get user statistics

**Admin** (`routes/admin_routes.py`):
- GET `/api/admin/stats` - System-wide statistics
- GET `/api/admin/users` - List all users
- DELETE `/api/admin/users/<user_id>` - Delete user
- GET `/api/admin/scans` - List all scans
- POST `/api/admin/tracker/add` - Add new tracker
- GET `/api/admin/logs` - View system logs

**Inspector** (`routes/inspector_routes.py`):
- POST `/api/inspector/analyze/<scan_id>` - Deep file analysis
- GET `/api/inspector/history` - Inspection history
- GET `/api/inspector/<inspection_id>` - Get inspection details
- DELETE `/api/inspector/<inspection_id>` - Delete inspection
- POST `/api/inspector/compare` - Compare two files

### 2. Frontend Modules (Existing - To Be Enhanced)

The frontend (`index.html`) has 9 modules:

1. **Dashboard** - Overview statistics and recent scans
2. **APK Upload** - File upload with drag-and-drop
3. **Permissions** - Permission analysis and risk assessment
4. **Trackers** - Tracking SDK detection
5. **Network Flow** - URL and network analysis
6. **Risk Scoring** - Overall risk assessment
7. **File Inspector** - Deep file analysis
8. **Reports** - Report generation and export
9. **Database** - Scan history management
10. **Admin Panel** - System administration (admin only)

### 3. Tailwind CSS v3 Integration (Next Step)

The current frontend uses custom CSS. To convert to Tailwind v3:

#### Current Custom CSS Classes to Replace:
- `.card` → Tailwind utility classes
- `.btn`, `.btn-primary`, `.btn-secondary` → Tailwind button classes
- `.nav-item`, `.nav-icon` → Tailwind navigation classes
- `.badge`, `.badge-high`, `.badge-medium`, `.badge-low` → Tailwind badge classes
- `.modal`, `.modal-content` → Tailwind modal classes
- `.table` → Tailwind table classes

#### Tailwind CDN (Already Included):
```html
<script src="https://cdn.tailwindcss.com"></script>
```

## 🚀 Setup Instructions

### Step 1: Install Backend Dependencies

```bash
cd backend_new
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Configure Environment

Edit `backend_new/.env`:
```env
MONGO_URI=mongodb://localhost:27017/
DB_NAME=apk_auditor
JWT_SECRET=your_secure_secret_key_here
FLASK_ENV=development
```

### Step 3: Start MongoDB

```bash
# macOS
brew services start mongodb-community

# Linux
sudo systemctl start mongodb

# Windows
net start MongoDB
```

### Step 4: Run Backend

```bash
cd backend_new
python app.py
```

Backend runs at: `http://localhost:5001`

### Step 5: Update Frontend API URL

Edit `js/api.js`:
```javascript
const API_BASE = 'http://localhost:5001/api';
```

### Step 6: Serve Frontend

```bash
python3 -m http.server 8081
```

Frontend accessible at: `http://localhost:8081/login.html`

## 🔐 Default Credentials

```
Email: admin@apkauditor.com
Password: admin123
```

## 📊 Database Collections

### users
- User accounts with bcrypt-hashed passwords
- Role-based access (user/admin)
- Scan count tracking

### scans
- Complete APK analysis results
- Permissions, trackers, risk scores
- File metadata and hashes

### reports
- Generated reports
- Links to scan data

### inspections
- Deep file analysis records
- Security assessments

### trackers
- Custom tracker database
- Admin-managed

### logs
- System activity logs
- Admin access only

## 🧪 Testing Workflow

### 1. Register/Login
```bash
curl -X POST http://localhost:5001/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@apkauditor.com","password":"admin123"}'
```

### 2. Upload APK
```bash
curl -X POST http://localhost:5001/api/scan/upload \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "apk=@/path/to/app.apk"
```

### 3. Get Scan Results
```bash
curl -X GET http://localhost:5001/api/scan/SCAN_ID \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### 4. Download Report
```bash
curl -X GET "http://localhost:5001/api/report/download/SCAN_ID?format=json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -o report.json
```

## 🎨 Frontend Tailwind Conversion Plan

### Phase 1: Replace Custom CSS Variables
Convert CSS variables to Tailwind config:

```javascript
tailwind.config = {
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#F5F1F0',
          100: '#E9DDDB',
          // ... rest of brand colors
        }
      }
    }
  }
}
```

### Phase 2: Convert Components

**Card Component**:
```html
<!-- Before -->
<div class="card">...</div>

<!-- After -->
<div class="bg-white rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-all">
  ...
</div>
```

**Button Component**:
```html
<!-- Before -->
<button class="btn btn-primary">Click</button>

<!-- After -->
<button class="px-5 py-2.5 bg-gradient-to-r from-brand-600 to-brand-500 text-white rounded-lg font-medium hover:shadow-lg transition-all">
  Click
</button>
```

**Badge Component**:
```html
<!-- Before -->
<span class="badge badge-high">HIGH</span>

<!-- After -->
<span class="px-3 py-1 bg-red-100 text-red-600 rounded-md text-xs font-semibold">
  HIGH
</span>
```

### Phase 3: Responsive Design
Use Tailwind responsive prefixes:
- `sm:` - 640px+
- `md:` - 768px+
- `lg:` - 1024px+
- `xl:` - 1280px+

## 🔧 Customization Guide

### Adding New Permission
Edit `backend_new/services/permission_analyzer.py`:

```python
"YOUR_PERMISSION": {
    "risk": "HIGH",
    "score": 8,
    "category": "Privacy",
    "description": "What it does",
    "privacy_impact": "Why it matters"
}
```

### Adding New Tracker
Edit `backend_new/services/tracker_detector.py`:

```python
"com.yourtracker.sdk": {
    "name": "Your Tracker",
    "company": "Company Name",
    "category": "Analytics",
    "website": "https://example.com",
    "privacy_score": 7
}
```

### Adjusting Risk Weights
Edit `backend_new/services/risk_calculator.py`:

```python
WEIGHTS = {
    "permissions": 0.35,  # Increase permission weight
    "trackers": 0.30,     # Increase tracker weight
    # ... adjust others
}
```

## 📈 Performance Optimization

### Backend
- Use MongoDB indexes on frequently queried fields
- Implement caching for demo apps
- Add background job queue for large APK analysis
- Compress API responses

### Frontend
- Lazy load modules
- Implement virtual scrolling for large lists
- Cache scan results in localStorage
- Use Web Workers for heavy computations

## 🐛 Common Issues

### Issue: MongoDB Connection Failed
**Solution**: Ensure MongoDB is running and URI is correct in `.env`

### Issue: Androguard Import Error
**Solution**: 
```bash
pip uninstall androguard
pip install androguard==3.3.5
```

### Issue: Port Already in Use
**Solution**: Change port in `app.py` or kill existing process

### Issue: CORS Error
**Solution**: Verify `ENABLE_CORS=True` in `.env` and frontend URL matches

### Issue: Token Expired
**Solution**: Login again to get fresh token

## 📚 Next Steps

1. ✅ **Backend Complete** - All services and routes implemented
2. ⏳ **Frontend Tailwind Conversion** - Convert custom CSS to Tailwind v3
3. ⏳ **Testing** - Comprehensive testing with real APK files
4. ⏳ **Documentation** - API documentation with Swagger/OpenAPI
5. ⏳ **Deployment** - Production deployment guide
6. ⏳ **CI/CD** - Automated testing and deployment

## 🎓 Learning Resources

- **Androguard**: https://androguard.readthedocs.io/
- **Flask Security**: https://flask.palletsprojects.com/en/3.0.x/security/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **MongoDB**: https://docs.mongodb.com/
- **JWT**: https://jwt.io/introduction

## 👥 Team Contributions

- **Riddhi**: Backend architecture and security implementation
- **Shreya**: Frontend design and user experience
- **Riya**: Database design and API integration
- **Priyanshu**: Testing and documentation

## 📞 Support

For issues or questions:
1. Check this guide
2. Review `backend_new/README.md`
3. Check API documentation
4. Review code comments

---

**Status**: Backend Complete ✅ | Frontend Tailwind Conversion Pending ⏳

**Last Updated**: April 15, 2026
