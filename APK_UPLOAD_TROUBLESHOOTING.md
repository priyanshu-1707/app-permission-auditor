"""
WHY APK UPLOAD MIGHT NOT BE WORKING - Troubleshooting Guide
==============================================================

This file documents common issues with APK uploads and solutions.
"""

# ─── Common Issues and Causes ──────────────────────────────────────────────────

ISSUES = {
    "Issue 1: 'No APK file provided' error": {
        "causes": [
            "Frontend not sending file as 'apk' form field",
            "File upload HTML form doesn't use multipart/form-data enctype",
            "JavaScript FormData not appending file with key 'apk'"
        ],
        "solution": """
        Check index.html file upload form:
        - Must have: enctype="multipart/form-data"
        - Must send FormData with: form.append('apk', file)
        - File input must be captured: const file = document.getElementById('fileInput').files[0]
        """,
        "test_command": """
        curl -X POST http://localhost:5000/api/scan/upload \\
          -H "Authorization: Bearer YOUR_TOKEN" \\
          -F "apk=@path/to/real.apk"
        """
    },

    "Issue 2: 'Invalid file type' error": {
        "causes": [
            "File extension is not .apk, .xapk, or .apks",
            "Filename has uppercase .APK instead of .apk",
            "File is not actually an APK (check extension)"
        ],
        "solution": """
        Allowed extensions (from config.py):
        - .apk (most common Android Package)
        - .xapk (split APK format)
        - .apks (APK sequence format)
        
        Make sure your file has the correct extension!
        """,
        "test": "File must end in .apk, .xapk, or .apks"
    },

    "Issue 3: 'File too large' error": {
        "causes": [
            "APK file exceeds MAX_FILE_MB (default: 100MB)",
            "Large games or apps with many assets"
        ],
        "solution": """
        In backend/config.py:
        MAX_FILE_MB = 100  # Change to larger value if needed
        
        Or compress the APK file before uploading
        """,
        "test": f"Default limit is 100MB"
    },

    "Issue 4: 'APK analysis failed' error": {
        "causes": [
            "androguard library cannot parse the APK",
            "APK file is corrupted or invalid ZIP file",
            "androguard not installed correctly",
            "APK uses newer Android format not supported by androguard 3.3.5"
        ],
        "solution": """
        Step 1: Verify androguard is installed:
        python -m pip install androguard==3.3.5 --upgrade
        
        Step 2: Test with a known good APK:
        - Use official APK from Google Play Store
        - Avoid modified/repackaged APKs
        
        Step 3: Check APK validity:
        unzip -t your_file.apk
        If unzip reports errors, APK is corrupted
        
        Step 4: Check backend logs:
        python app.py  (look for error messages)
        """,
        "test": "Try with a real APK from Play Store"
    },

    "Issue 5: 'Invalid token' error": {
        "causes": [
            "No Authorization header sent",
            "Token is expired or malformed",
            "Login was not performed before upload",
            "Frontend not saving token to localStorage"
        ],
        "solution": """
        Step 1: Login first through /login.html
        Step 2: Verify token in browser console:
        localStorage.getItem('apa_token')
        
        Step 3: Check Authorization header:
        Must send: Authorization: Bearer <TOKEN>
        
        Step 4: If using curl:
        curl ... -H "Authorization: Bearer <YOUR_TOKEN_HERE>"
        """,
        "test": "Login to http://localhost:8080/login.html first"
    },

    "Issue 6: 'CORS error' when accessing from file://": {
        "causes": [
            "Opening HTML directly from file system (file:// protocol)",
            "Browser blocks CORS for local files",
            "Not using http.server"
        ],
        "solution": """
        MUST use HTTP server, NOT file:// protocol
        
        Start server in project root:
        python3 -m http.server 8080
        
        Then access:
        http://localhost:8080/login.html  ✓ CORRECT
        NOT: file:///Users/...  ✗ WRONG (causes CORS error)
        """,
        "test": "Always use http:// or https://, never file://"
    },

    "Issue 7: 'No module named androguard' error": {
        "causes": [
            "androguard not installed in virtual environment",
            "Wrong Python interpreter being used",
            "Virtual environment not activated"
        ],
        "solution": """
        Step 1: Activate venv:
        cd backend
        source venv/bin/activate  (Mac/Linux)
        venv\\Scripts\\activate    (Windows)
        
        Step 2: Install androguard:
        pip install androguard==3.3.5
        
        Step 3: Verify installation:
        python -c "from androguard.misc import AnalyzeAPK; print('OK')"
        
        Step 4: Restart Flask:
        python app.py
        """,
        "test": "Run: python -c \"from androguard.misc import AnalyzeAPK\""
    },

    "Issue 8: Upload works but 'Server not reachable' in browser": {
        "causes": [
            "Flask backend (port 5000) not running",
            "Frontend trying to call wrong API URL",
            "Network/firewall blocking localhost:5000"
        ],
        "solution": """
        Step 1: Make sure Flask is running:
        Backend Terminal: python app.py
        
        Step 2: Verify it's responding:
        curl http://localhost:5000
        Should see: "App Permission Auditor API is running"
        
        Step 3: Check API base URL in js/api.js:
        const API_BASE = 'http://localhost:5000/api';
        Must match your Flask server port
        """,
        "test": "curl http://localhost:5000  or visit in browser"
    }
}

# ─── Quick Diagnosis Flow ──────────────────────────────────────────────────────

DIAGNOSIS_CHECKLIST = """
QUICK DIAGNOSIS - APK Upload Not Working
═════════════════════════════════════════

□ Step 1: Check Frontend is running
  Run: python3 -m http.server 8080
  Test: Can you access http://localhost:8080/login.html?

□ Step 2: Check Backend is running
  Run: python app.py
  Test: curl http://localhost:5000 → should respond

□ Step 3: Check you're logged in
  Must login at http://localhost:8080/login.html first
  Verify: localStorage.getItem('apa_token') has value

□ Step 4: Check file format
  File must end in .apk, .xapk, or .apks
  Test: file your_file.apk → should show "cannot open"

□ Step 5: Check file size
  Default max: 100MB
  Check file size: ls -lh your_file.apk

□ Step 6: Test upload with curl
  curl -X POST http://localhost:5000/api/scan/upload \\
    -H "Authorization: Bearer YOUR_TOKEN" \\
    -F "apk=@your_file.apk"

□ Step 7: Check Flask logs
  Look for error messages in Flask terminal window
  They will show exact failure reason

□ Step 8: Verify androguard works
  python -c "from androguard.misc import AnalyzeAPK; print('OK')"
"""

# ─── Testing APK Upload Locally (Python) ──────────────────────────────────────

PYTHON_TEST_EXAMPLE = """
# Test APK upload without using the web interface

from config import scans_col, users_col
from utils.file_upload import save_apk, delete_apk
from services.apk_analyzer import analyze_apk
import datetime

# Step 1: Save a real APK file
with open('path/to/real.apk', 'rb') as f:
    from flask import FileStorage
    file = FileStorage(stream=f, filename='app.apk')
    result = save_apk(file)
    
    if result['success']:
        print(f"✓ File saved: {result['path']}")
        
        # Step 2: Analyze it
        apk_data = analyze_apk(result['path'])
        
        if apk_data['success']:
            print(f"✓ APK analyzed successfully")
            print(f"  App: {apk_data['metadata']['app_name']}")
            print(f"  Package: {apk_data['metadata']['package']}")
            print(f"  Permissions: {len(apk_data['permissions'])}")
        else:
            print(f"✗ Analysis failed: {apk_data['error']}")
    else:
        print(f"✗ Save failed: {result['error']}")
"""

# ─── Known Limitations ─────────────────────────────────────────────────────────

KNOWN_LIMITATIONS = """
KNOWN LIMITATIONS WITH APK UPLOADS
═══════════════════════════════════

1. androguard 3.3.5 compatibility
   - May not support very latest Android APK format
   - Some apps with newer Android build tools might fail
   - Solution: Download APK from Play Store (properly built)

2. Large APKs (games)
   - Analyzing large games can be slow (1-2 minutes)
   - Takes disk space during analysis
   - Solution: Increase MAX_FILE_MB in config.py if needed

3. Obfuscated APKs
   - Some apps use code obfuscation
   - androguard can still extract permissions but classes are unreadable
   - This is expected behavior

4. Regional versions
   - Some apps have region-locked versions on Play Store
   - May not be analyzable from all locations
   - Solution: Use internationally available APKs
"""

print(__doc__)
