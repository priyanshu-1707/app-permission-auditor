# App Permission Auditor - Complete Setup & Run Guide

## 📋 Quick Reference - Copy & Paste Commands

### All-in-One Setup (Run in Terminal)
```bash
cd /Users/mac/Downloads/app_permission_auditor-3
source backend/venv/bin/activate
pip install -r backend/requirements.txt
python backend/app.py
```

---

## 🔧 Detailed Step-by-Step Instructions

### **STEP 1: Open Terminal and Navigate to Project**

```bash
# Open terminal and go to the project folder
cd /Users/mac/Downloads/app_permission_auditor-3

# Verify you're in the correct directory
pwd

# You should see:
# /Users/mac/Downloads/app_permission_auditor-3
```

**✅ Expected Output:**
```
/Users/mac/Downloads/app_permission_auditor-3
```

---

### **STEP 2: Activate Python Virtual Environment**

```bash
# Activate the virtual environment
source backend/venv/bin/activate

# Your terminal prompt should now show (venv) at the beginning
# Example: (venv) mac@MacBook app_permission_auditor-3 %
```

**✅ Expected Output:**
```
(venv) mac@MacBook app_permission_auditor-3 %
```

**⚠️ If virtual environment doesn't exist, create it:**
```bash
python3 -m venv backend/venv
source backend/venv/bin/activate
```

---

### **STEP 3: Install Python Dependencies**

```bash
# Make sure you're in the backend directory or use full path
pip install -r backend/requirements.txt

# Or explicitly specify the requirements file path
pip install -r /Users/mac/Downloads/app_permission_auditor-3/backend/requirements.txt

# Watch for the output - should take 1-2 minutes
```

**✅ Expected Output:**
```
Successfully installed Flask-3.0.0 Flask-CORS-4.0.0 PyMongo-4.3.3 PyJWT-2.8.0 ...
```

**⚠️ If you get errors, install one-by-one:**
```bash
pip install Flask==3.0.0
pip install Flask-CORS==4.0.0
pip install PyMongo==4.3.3
pip install PyJWT==2.8.0
pip install bcrypt==4.1.2
pip install python-dotenv==1.0.0
pip install cryptography==41.0.0
pip install androguard==3.3.5
pip install PyMuPDF==1.24.1
pip install pdfplumber==0.10.3
pip install python-magic==0.4.27
pip install requests==2.31.0
```

---

### **STEP 4: Check if MongoDB is Running**

```bash
# Check if MongoDB is running
brew services list | grep mongodb

# Or check MongoDB status directly
mongosh --eval "db.adminCommand('ping')"
```

**✅ Expected Output (if running):**
```
{ ok: 1 }
```

**If MongoDB is NOT running, start it:**

```bash
# Start MongoDB service
brew services start mongodb-community

# Wait for message:
# ==> Successfully started `mongodb-community`
```

**Verify MongoDB started:**
```bash
brew services list | grep mongodb

# Should show: ✓ mongodb-community started
```

---

### **STEP 5: Set Up Environment Variables (Optional but Recommended)**

```bash
# Navigate to backend folder
cd /Users/mac/Downloads/app_permission_auditor-3/backend

# Copy environment template
cp .env.example .env

# Edit .env file with your settings (optional)
nano .env
# Or use your preferred editor: vim .env, code .env, etc.
```

**Sample .env contents:**
```properties
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
MONGODB_URI=mongodb://localhost:27017/app_permission_auditor
JWT_EXPIRY_HOURS=24
MAX_FILE_SIZE=104857600
VIRUSTOTAL_API_KEY=your-api-key-here
```

---

### **STEP 6: Create Admin User (Optional)**

```bash
# Make sure you're in the backend directory
cd /Users/mac/Downloads/app_permission_auditor-3/backend

# Run the admin creation script
python create_admin.py

# Follow the prompts to create an admin user
# Username: admin
# Email: admin@example.com
# Password: your_secure_password
```

---

### **STEP 7: Start the Flask Backend Server**

```bash
# Make sure virtual environment is activated
# (you should see (venv) in your terminal prompt)

# Navigate to project root
cd /Users/mac/Downloads/app_permission_auditor-3

# Start Flask development server
python backend/app.py

# Or with explicit path
/Users/mac/Downloads/app_permission_auditor-3/backend/venv/bin/python \
  /Users/mac/Downloads/app_permission_auditor-3/backend/app.py
```

**✅ Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: xxx-xxx-xxx
```

**Backend is now running at:** `http://localhost:5000`

---

### **STEP 8: Open New Terminal Tab for Frontend**

**While backend is running, open a NEW terminal tab/window:**

```bash
# Press Cmd+T (Mac) to open new tab in Terminal
# Or open a new terminal window

# Navigate to project directory
cd /Users/mac/Downloads/app_permission_auditor-3

# Start simple HTTP server for frontend
# Option 1: Using Python built-in server (recommended)
python3 -m http.server 8080

# Option 2: Using PHP server
php -S localhost:8080

# Option 3: Using Node.js http-server
npx http-server -p 8080
```

**✅ Expected Output:**
```
Serving HTTP on 0.0.0.0 port 8080 (http://0.0.0.0:8080/) ...
```

**Frontend is now running at:** `http://localhost:8080`

---

## 🌐 Access the Application

Open your web browser and go to:

### **Frontend (Web Interface):**
```
http://localhost:8080
```

You should see the login page. If not, click on:
- `http://localhost:8080/index.html` - Dashboard
- `http://localhost:8080/login.html` - Login page
- `http://localhost:8080/signup.html` - Sign up page

### **Backend API (Test endpoint):**
```
http://localhost:5000/api/auth/me
```

Should return:
```json
{
  "error": "Invalid token"
}
```

This confirms backend is working!

---

## 📝 Complete Terminal Session Example

### **Terminal 1 (Backend):**
```bash
$ cd /Users/mac/Downloads/app_permission_auditor-3

$ source backend/venv/bin/activate
(venv) $ 

(venv) $ pip install -r backend/requirements.txt
Successfully installed Flask-3.0.0 Flask-CORS-4.0.0 ...

(venv) $ python backend/app.py
 * Running on http://127.0.0.1:5000
```

### **Terminal 2 (Frontend) - New Tab:**
```bash
$ cd /Users/mac/Downloads/app_permission_auditor-3

$ python3 -m http.server 8080
Serving HTTP on 0.0.0.0 port 8080 ...
```

### **Browser:**
Open `http://localhost:8080` and register/login

---

## 🛠️ Troubleshooting

### **Problem: "No module named 'flask'" or dependency errors**

```bash
# Make sure virtual environment is activated
source backend/venv/bin/activate

# Should show (venv) prompt. Then reinstall:
pip install --upgrade pip
pip install -r backend/requirements.txt
```

### **Problem: "Address already in use" on port 5000**

```bash
# Find what's using port 5000
lsof -i :5000

# Kill the process (replace PID with actual process ID)
kill -9 <PID>

# Or use different port
python backend/app.py --port 5001
```

### **Problem: "Address already in use" on port 8080**

```bash
# Find what's using port 8080
lsof -i :8080

# Kill the process
kill -9 <PID>

# Or use different port
python3 -m http.server 8081
```

### **Problem: MongoDB connection failed**

```bash
# Check if MongoDB is running
brew services list | grep mongodb

# Start MongoDB if not running
brew services start mongodb-community

# Check MongoDB connectivity
mongosh --eval "db.adminCommand('ping')"
```

### **Problem: "Module not found" errors**

```bash
# Ensure you're in the correct virtual environment
which python

# Should show: /Users/mac/Downloads/app_permission_auditor-3/backend/venv/bin/python

# If not, activate it:
source backend/venv/bin/activate

# Then install requirements
pip install -r backend/requirements.txt
```

### **Problem: File upload fails or returns errors**

```bash
# Check if uploads directory exists
ls -la /Users/mac/Downloads/app_permission_auditor-3/backend/uploads/

# Create if missing
mkdir -p /Users/mac/Downloads/app_permission_auditor-3/backend/uploads

# Check permissions
chmod 755 /Users/mac/Downloads/app_permission_auditor-3/backend/uploads
```

---

## 🚀 Advanced Options

### **Run Backend in Background (Optional)**

```bash
# Run backend in the background
nohup python backend/app.py > backend.log 2>&1 &

# Check if it's running
lsof -i :5000

# View logs
tail -f backend.log

# Stop background process
pkill -f "python backend/app.py"
```

### **Run Frontend in Background (Optional)**

```bash
# Run frontend server in background
nohup python3 -m http.server 8080 > frontend.log 2>&1 &

# Stop
pkill -f "http.server"
```

### **Use Production Server (Gunicorn)**

```bash
# Install gunicorn
pip install gunicorn

# Run backend with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
```

---

## 📊 Testing the Application

Once running, test these features:

### **1. User Registration**
```
- Go to http://localhost:8080/signup.html
- Register with username and password
- You'll be redirected to login
```

### **2. User Login**
```
- Go to http://localhost:8080/login.html
- Login with registered credentials
- Should see the dashboard
```

### **3. API Testing with curl**

```bash
# Test backend health
curl http://localhost:5000/api/health

# Get permissions database
curl -X GET http://localhost:5000/api/permissions/list

# Get tracker database
curl -X GET http://localhost:5000/api/trackers/database

# Login (get token)
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# Use token to access protected endpoints
curl -X GET http://localhost:5000/api/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 🎯 Summary Checklist

✅ **Before Starting:**
- [ ] Navigate to `/Users/mac/Downloads/app_permission_auditor-3`
- [ ] Verify Python 3.8+ is installed (`python3 --version`)
- [ ] Verify MongoDB is installed (`brew services list`)

✅ **Startup Steps:**
- [ ] Activate virtual environment: `source backend/venv/bin/activate`
- [ ] Install dependencies: `pip install -r backend/requirements.txt`
- [ ] Start MongoDB: `brew services start mongodb-community`
- [ ] Start backend: `python backend/app.py`
- [ ] Start frontend (new terminal): `python3 -m http.server 8080`

✅ **Access Application:**
- [ ] Frontend: http://localhost:8080
- [ ] Backend API: http://localhost:5000
- [ ] Login/Register to start using

---

## 📞 Quick Command Reference

| Command | Purpose |
|---------|---------|
| `cd /Users/mac/Downloads/app_permission_auditor-3` | Navigate to project |
| `source backend/venv/bin/activate` | Activate virtual environment |
| `pip install -r backend/requirements.txt` | Install dependencies |
| `brew services start mongodb-community` | Start MongoDB |
| `python backend/app.py` | Start Flask backend |
| `python3 -m http.server 8080` | Start HTTP frontend server |
| `lsof -i :5000` | Check if port 5000 is in use |
| `lsof -i :8080` | Check if port 8080 is in use |
| `kill -9 <PID>` | Stop a process |
| `pkill -f "python backend/app.py"` | Stop backend server |
| `brew services stop mongodb-community` | Stop MongoDB |

---

## 🎓 Project Structure Reference

```
app_permission_auditor-3/
├── backend/                    # Flask backend
│   ├── app.py                 # Main Flask app
│   ├── config.py              # Configuration
│   ├── requirements.txt        # Python dependencies
│   ├── venv/                  # Virtual environment
│   ├── routes/                # API routes
│   │   ├── auth_routes.py
│   │   ├── scan_routes.py
│   │   └── ...
│   ├── services/              # Analysis services
│   │   ├── apk_analyzer.py
│   │   ├── permission_risk.py
│   │   ├── tracker_detector.py
│   │   ├── risk_score.py
│   │   └── file_inspector.py
│   ├── models/                # Database models
│   └── uploads/               # Uploaded APK files
├── frontend/                  # Frontend files (root)
│   ├── index.html            # Main dashboard
│   ├── login.html            # Login page
│   ├── signup.html           # Registration page
│   └── js/
│       └── api.js            # Frontend API client
└── database/                 # MongoDB data
```

---

**✨ You're all set! Happy analyzing! ✨**
