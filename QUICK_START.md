# Quick Start Guide - App Permission Auditor

## 🚀 Get Running in 5 Minutes

### Prerequisites
- Python 3.8+
- MongoDB running
- Terminal/Command Prompt

### Step 1: Setup Backend (2 minutes)

```bash
# Navigate to new backend
cd backend_new

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Start Backend (30 seconds)

```bash
# Still in backend_new directory
python app.py
```

You should see:
```
==================================================
  🛡️  App Permission Auditor - Enhanced Security Backend
==================================================
✅ MongoDB connected: apk_auditor
✅ Default admin user created
   Email: admin@apkauditor.com
   Password: admin123
==================================================
  🚀 Server running at: http://localhost:5001
  📚 API Docs: http://localhost:5001/api/status
==================================================
```

### Step 3: Start Frontend (30 seconds)

Open a NEW terminal:

```bash
# In project root directory
python3 -m http.server 8081
```

### Step 4: Access Application (1 minute)

1. Open browser: http://localhost:8081/login.html
2. Login with:
   - Email: `admin@apkauditor.com`
   - Password: `admin123`
3. You're in! 🎉

## 🧪 Test the System

### Option 1: Use Demo Apps (No APK needed)
1. Click "APK Upload" in sidebar
2. Scroll to "Demo Apps" section
3. Click "View Analysis" on any demo app
4. See instant results!

### Option 2: Upload Real APK
1. Click "APK Upload" in sidebar
2. Drag & drop an APK file
3. Wait for analysis (10-30 seconds)
4. View comprehensive results

## 📊 What You Can Do

### User Features
- ✅ Upload and analyze APK files
- ✅ View permission risks
- ✅ Detect tracking SDKs
- ✅ See risk scores
- ✅ Generate reports (JSON/CSV)
- ✅ View scan history
- ✅ Deep file inspection

### Admin Features (login as admin)
- ✅ View all users
- ✅ System statistics
- ✅ Manage scans
- ✅ Add custom trackers
- ✅ View system logs

## 🔍 API Testing

### Test Authentication
```bash
curl -X POST http://localhost:5001/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@apkauditor.com","password":"admin123"}'
```

### Test Demo Apps
```bash
curl http://localhost:5001/api/scan/demo
```

### Test Status
```bash
curl http://localhost:5001/api/status
```

## 🐛 Troubleshooting

### Backend won't start
**Problem**: `MongoDB connection failed`
**Solution**: Start MongoDB
```bash
brew services start mongodb-community  # macOS
sudo systemctl start mongodb           # Linux
net start MongoDB                      # Windows
```

### Port already in use
**Problem**: `Address already in use`
**Solution**: Change port in `app.py`:
```python
app.run(debug=True, host="0.0.0.0", port=5002)  # Change 5001 to 5002
```

Then update `js/api.js`:
```javascript
const API_BASE = 'http://localhost:5002/api';  # Change 5001 to 5002
```

### Frontend shows "Server not reachable"
**Problem**: Backend not running or wrong URL
**Solution**: 
1. Check backend is running at http://localhost:5001
2. Check `js/api.js` has correct URL
3. Check browser console for errors

### Can't login
**Problem**: Invalid credentials
**Solution**: Use default admin account:
- Email: `admin@apkauditor.com`
- Password: `admin123`

## 📁 Project Structure

```
app_permission_auditor/
├── backend_new/              # New enhanced backend
│   ├── app.py               # Main Flask app
│   ├── config.py            # Configuration
│   ├── requirements.txt     # Dependencies
│   ├── .env                 # Environment variables
│   ├── routes/              # API endpoints
│   ├── services/            # Analysis services
│   └── utils/               # Utilities
├── js/
│   └── api.js               # Frontend API client
├── index.html               # Main dashboard
├── login.html               # Login page
└── signup.html              # Registration page
```

## 🎯 Next Steps

1. ✅ **Test with Demo Apps** - No APK needed
2. ✅ **Upload Real APK** - Test full analysis
3. ✅ **Generate Reports** - Export results
4. ✅ **Explore Admin Panel** - System management
5. ⏳ **Read Full Documentation** - `IMPLEMENTATION_GUIDE.md`

## 📚 Documentation

- **Full Guide**: `IMPLEMENTATION_GUIDE.md`
- **Backend README**: `backend_new/README.md`
- **Project Summary**: `PROJECT_SUMMARY.md`
- **Original Setup**: `SETUP.txt`

## 🎉 You're Ready!

The system is now running with:
- ✅ Enhanced security backend
- ✅ 50+ permission analysis
- ✅ 30+ tracker detection
- ✅ Multi-factor risk scoring
- ✅ JWT authentication
- ✅ Rate limiting
- ✅ Report generation

**Happy Analyzing! 🔐**

---

**Need Help?**
- Check `IMPLEMENTATION_GUIDE.md` for detailed instructions
- Review `backend_new/README.md` for API documentation
- Check browser console for frontend errors
- Check terminal for backend errors
