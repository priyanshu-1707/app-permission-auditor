# Demo Apps Now Visible on Website! ✨

## What Changed?

Demo apps are now **integrated into the website** and display in the Upload & Processing module!

---

## How to Access Demo Apps

### **Step 1: Login**
- Open: http://localhost:8080/login.html
- Email: `admin@apkauditor.com`
- Password: `admin123`

### **Step 2: Go to Upload Module**
- Click the sidebar: **APK Upload** button
- You'll see the "Demo Apps (Pre-analyzed)" section

### **Step 3: View Demo Apps**
Four demo apps are displayed as clickable cards:

1. **SocialChat Pro** (HIGH RISK 🔴)
   - 3 trackers: Google Analytics, Facebook Ads, Firebase Crashlytics
   - Risk Score: 8.2/10
   - Permissions: Location, Contacts, Camera, Microphone

2. **NotePad Simple** (LOW RISK 🟢)
   - 1 tracker: Firebase Analytics
   -  Risk Score: 2.1/10
   - Permissions: External Storage

3. **ShopHub** (HIGH RISK 🔴)
   - 4 trackers: AdMob, AppsFlyer, Adjust, Firebase
   - Risk Score: 6.5/10
   - Permissions: Fine Location, Coarse Location

4. **Medieval Quest RPG** (HIGH RISK 🔴)
   - 5 trackers: Unity Ads, AppLovin, Mixpanel, MoPub, Play Services
   - Risk Score: 7.8/10
   - Permissions: Internet, External Storage, Phone State

---

## Features of Demo Apps Display

✅ **No APK Upload Needed** - View pre-analyzed permission data instantly
✅ **Clickable Cards** - Click any card to see detailed analysis
✅ **Risk Level Badges** - HIGH, MEDIUM, LOW indicators
✅ **Quick Stats** - Tracker count and risk score at a glance
✅ **Permission Preview** - Preview of risky permissions

---

## Click a Demo App to See:

When you click "View Analysis" on any demo app, you'll see:

- **App Name & Package**
- **Risk Metrics:**
  - Total Trackers Detected
  - Risk Score (0-10)
  - Risk Level Classification
  
- **Detected Trackers** (full list):
  - Tracker name
  - Company that owns it
  - Privacy implications
  
- **Risky Permissions** (all dangerous permissions in the app)

---

## Backend API Endpoints

If you want to access demo data programmatically:

### **Get All Demo Apps**
```bash
curl http://localhost:5000/api/scan/demo
```

### **Get Specific Demo App (IDs 0-3)**
```bash
curl http://localhost:5000/api/scan/demo/0
curl http://localhost:5000/api/scan/demo/1
curl http://localhost:5000/api/scan/demo/2
curl http://localhost:5000/api/scan/demo/3
```

### **Example Response:**
```json
{
  "success": true,
  "demo_app": {
    "app_name": "SocialChat Pro",
    "package": "com.socialchat.pro",
    "risk_score": 8.2,
    "risk_level": "HIGH",
    "trackers_detected": [...],
    "risky_permissions": [...],
    "urls_detected": [...]
  }
}
```

---

## Technical Implementation

### **Backend** (`backend/routes/scan_routes.py`)
- **GET /api/scan/demo** - Returns all 4 demo apps
- **GET /api/scan/demo/<id>** - Returns specific demo app
- Routes import from `services/demo_app_trackers.py`

### **Frontend** (`index.html` + `js/api.js`)
- **ScanAPI.getDemoApps()** - Fetch all demo apps
- **ScanAPI.getDemoApp(id)** - Fetch specific demo
- **loadDemoApps()** - Load and render cards when visiting Upload module
- **viewDemoApp(id)** - Show detailed modal when clicking a card

### **How It Works:**
1. User clicks "APK Upload" in sidebar
2. `showModule('upload')` is triggered
3. `loadDemoApps()` is called automatically
4. Fetches from `/api/scan/demo` endpoint
5. Renders 4 cards in the demo apps section
6. Click any card → `viewDemoApp(id)` → Shows detailed modal

---

## No Authentication Required for Demo Apps

**Important:** The demo endpoints `/api/scan/demo` and `/api/scan/demo/<id>` do **NOT** require a JWT token! 

This means:
- Demo apps can be viewed even without logging in (by calling the API directly)
- But in the website, you still need to login to use other features

---

## Perfect for:

✅ **Testing the UI** without needing real APK files
✅ **Showcasing features** to others
✅ **Understanding permission tracking** with real examples
✅ **Demo presentations** - no slow APK analysis needed
✅ **Development** - test the report generation with demo data

---

## File Structure

```
App Permission Auditor/
├── backend/
│   ├── routes/
│   │   └── scan_routes.py          ← Demo endpoints here
│   └── services/
│       └── demo_app_trackers.py    ← Demo data here
├── js/
│   └── api.js                       ← ScanAPI.getDemoApps()
└── index.html                       ← Demo UI cards & modal
```

---

## Summary

**The demo apps feature is now fully integrated into the website!** 

Users can:
1. Login to the website
2. Click "APK Upload" in the sidebar
3. See 4 pre-analyzed demo apps
4. Click any card to view detailed analysis
5. Understand how permission tracking works

No special setup needed - just access the website normally!

