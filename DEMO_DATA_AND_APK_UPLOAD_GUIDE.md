# App Permission Auditor - Demo Data & APK Upload Guide

## Summary of Changes Made

### 1. **Created Demo App Trackers Module** ✅
**File:** `backend/services/demo_app_trackers.py`

**Purpose:** Isolated module for testing UI without needing real APK files.

**What it contains:**
- 4 complete demo apps with realistic tracking data:
  - **Demo 1:** SocialChat Pro (HIGH RISK - social media app)
  - **Demo 2:** NotePad Simple (LOW RISK - simple utility)
  - **Demo 3:** ShopHub (HIGH RISK - e-commerce with location tracking)
  - **Demo 4:** Medieval Quest RPG (HIGH RISK - game with heavy ads)

**Each demo app includes:**
- Tracker detection (AdMob, Facebook Ads, Firebase, Unity Ads, AppsFlyer, etc.)
- Risky permissions (location, contacts, camera, microphone, etc.)
- Risk score and risk level
- Detected URLs and analytics endpoints

**How to use in your routes:**
```python
from services.demo_app_trackers import get_demo_app, get_all_demo_apps

# Get a single demo app
demo = get_demo_app(0)  # Returns DEMO_APP_1

# Get all 4 demo apps
all_demos = get_all_demo_apps()

# Get summary
summary = get_demo_app_summary()
```

**Why it's isolated:**
- Doesn't depend on APK analyzer or androguard
- Can be used independently for UI testing
- Won't affect other modules if demo data changes

---

## Why APK Upload Might Not Be Working

### **Issue #1: Invalid APK File**
**Symptom:** "APK analysis failed" error
**Probable Cause:** File is not a valid Android APK file
**Solutions:**
1. Download APK from official Google Play Store
2. Verify file with command:
   ```bash
   unzip -t your_file.apk
   # Should show: "Archive:  your_file.apk is OK"
   ```
3. Avoid modified or repackaged APKs
4. Check that file extension is `.apk` (not `.APK` or other)

### **Issue #2: androguard Installation Problem**
**Symptom:** "No module named androguard" or immediate analyzer failure
**Solutions:**
1. Verify installation in venv:
   ```bash
   cd backend
   source venv/bin/activate  # Mac/Linux
   python -c "from androguard.misc import AnalyzeAPK; print('OK')"
   ```

2. If not installed:
   ```bash
   pip install androguard==3.3.5
   ```

3. If still not working, upgrade:
   ```bash
   pip install androguard==3.3.5 --upgrade --force-reinstall
   ```

### **Issue #3: Token/Authentication Error**
**Symptom:** "Invalid token" when uploading
**Solutions:**
1. Must login first at http://localhost:8080/login.html
2. Use default credentials:
   - Email: `admin@apkauditor.com`
   - Password: `admin123`
3. Verify token is in localStorage:
   ```javascript
   // In browser console
   localStorage.getItem('apa_token')  // Should not be null
   ```

### **Issue #4: File Size Exceeds Limit**
**Symptom:** "File too large" error
**Default Limit:** 100MB
**Solution:** Edit `backend/config.py`:
```python
MAX_FILE_MB = 200  # Increase to 200MB (or your desired size)
```

### **Issue #5: CORS or Server Connection Error**
**Symptom:** "Server not reachable" or CORS error
**Causes:** 
- Flask backend not running
- Frontend not served via HTTP server
**Solutions:**
```bash
# Terminal 1 - Start Backend
cd /Users/mac/Downloads/app_permission_auditor-3/backend
source venv/bin/activate
python app.py

# Terminal 2 - Start Frontend
cd /Users/mac/Downloads/app_permission_auditor-3
python3 -m http.server 8080

# Then access
http://localhost:8080/login.html
```

---

## Recent Improvements Made to APK Upload

### **1. Enhanced Error Messages**
**File:** `backend/services/apk_analyzer.py`

**What changed:**
- Added file existence validation
- Detects if file is not a valid ZIP archive
- Provides specific error messages for androguard failures
- Handles missing metadata gracefully
- Better logging for debugging

**Example error messages:**
- "File not found" → exact path shown
- "File is not a valid APK (not a ZIP archive)" → user knows to check file
- "APK missing AndroidManifest.xml" → specific corruption detected

### **2. Improved File Upload Validation**
**File:** `backend/utils/file_upload.py`

**What changed:**
- Better validation of file object
- Checks for empty files
- Verifies file was actually saved
- File size consistency check
- Permission and I/O error handling
- Detailed error messages for all failure scenarios

**Example error messages:**
- "No file selected. Please choose an APK file"
- "File type '.txt' not allowed. Allowed types: .apk, .xapk, .apks"
- "File too large: 250.5MB. Maximum allowed: 100MB"

### **3. Comprehensive Troubleshooting Document**
**File:** `APK_UPLOAD_TROUBLESHOOTING.md`

Contains:
- 8 common issues with detailed solutions
- Quick diagnosis checklist
- Python testing examples
- Known limitations of androguard

---

## Testing APK Upload

### **Test 1: Check androguard works**
```bash
cd backend
source venv/bin/activate
python -c "from androguard.misc import AnalyzeAPK; print('✓ androguard OK')"
```

### **Test 2: Verify files endpoint**
```bash
curl http://localhost:5000/
# Should return: {"message": "App Permission Auditor API is running", ...}
```

### **Test 3: Login and get token**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@apkauditor.com","password":"admin123"}'
```

### **Test 4: Upload a real APK** (requires valid APK file)
```bash
# Get token from Test 3, then:
curl -X POST http://localhost:5000/api/scan/upload \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -F "apk=@/path/to/real.apk"
```

---

## File Structure Reference

```
backend/
├── services/
│   ├── apk_analyzer.py          ← IMPROVED (better error handling)
│   ├── demo_app_trackers.py     ← NEW (4 demo apps)
│   ├── permission_risk.py
│   ├── risk_score.py
│   ├── tracker_detector.py
│   └── __init__.py
├── utils/
│   ├── file_upload.py           ← IMPROVED (better validation)
│   ├── jwt_auth.py
│   └── __init__.py
├── routes/
│   ├── scan_routes.py           (uses improved apk_analyzer & file_upload)
│   ├── auth_routes.py
│   ├── report_routes.py
│   └── admin_routes.py
└── app.py
```

---

## Quick Start - Upload an APK

1. **Have Flask running:**
   ```bash
   cd backend && python app.py
   ```

2. **Have Frontend server running:**
   ```bash
   python3 -m http.server 8080
   ```

3. **Open in browser:**
   ```
   http://localhost:8080/login.html
   ```

4. **Login with:**
   - Email: `admin@apkauditor.com`
   - Password: `admin123`

5. **Upload APK:**
   - Go to "Scan" tab
   - Click "Upload APK"
   - Select a **real, valid APK file** (not a fake ZIP)
   - Click upload

6. **If it fails:**
   - Check Flask terminal for error message
   - Verify APK file is valid: `unzip -t your_file.apk`
   - Check that it's not corrupted
   - Try a different APK from Play Store

---

## How to Use Demo Trackers

### **Option 1: Programmatically (Python)**
```python
from services.demo_app_trackers import get_demo_app

# In your scan route:
demo = get_demo_app(0)  # Get first demo app
return jsonify({
    "success": True,
    "demo": True,
    "trackers": demo["trackers_detected"],
    "risk_score": demo["risk_score"]
})
```

### **Option 2: Create a Route for Demo Data**
```python
@scan_bp.route("/demo/<int:demo_id>", methods=["GET"])
def get_demo_scan(demo_id):
    from services.demo_app_trackers import get_demo_app
    demo = get_demo_app(demo_id)
    if demo:
        return jsonify({"success": True, "data": demo}), 200
    return jsonify({"error": "Demo not found"}), 404
```

### **Option 3: Use in Frontend (with curl)**
```bash
# After login, call:
curl -H "Authorization: Bearer TOKEN" \
  http://localhost:5000/api/scan/demo/0
```

---

## Notes

- **Demo module is completely isolated:** It doesn't import or depend on androguard, APK analyzer, or any complex service
- **No side effects:** Adding demo data doesn't affect normal APK upload flow
- **Easy to extend:** Add more demo apps by following the same format
- **Useful for UI development:** Can show mock data while real APK analysis is being fixed

---

## Need More Help?

1. **Check logs:** Run `python app.py` in terminal and watch for error messages
2. **Use troubleshooting guide:** See `APK_UPLOAD_TROUBLESHOOTING.md`
3. **Verify setup:** Follow the "Quick Start" section above
4. **Test individual components:** Use the test commands in "Testing APK Upload" section

