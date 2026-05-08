# App Permission Auditor - System Architecture

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND LAYER                          │
│                     (HTML/CSS/JavaScript)                       │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │Dashboard │  │  Upload  │  │Permission│  │ Trackers │      │
│  │  Module  │  │  Module  │  │  Module  │  │  Module  │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │ Network  │  │   Risk   │  │Inspector │  │ Reports  │      │
│  │  Module  │  │  Module  │  │  Module  │  │  Module  │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐                                    │
│  │ Database │  │  Admin   │                                    │
│  │  Module  │  │  Panel   │                                    │
│  └──────────┘  └──────────┘                                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/HTTPS
                              │ REST API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API GATEWAY LAYER                          │
│                      (Flask + CORS)                             │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────────┐  ┌──────────────────┐                   │
│  │  Rate Limiter    │  │  JWT Auth        │                   │
│  │  (100 req/hour)  │  │  Middleware      │                   │
│  └──────────────────┘  └──────────────────┘                   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      ROUTE LAYER                                │
│                   (Flask Blueprints)                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │   Auth   │  │   Scan   │  │  Report  │  │Dashboard │      │
│  │  Routes  │  │  Routes  │  │  Routes  │  │  Routes  │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐                                    │
│  │  Admin   │  │Inspector │                                    │
│  │  Routes  │  │  Routes  │                                    │
│  └──────────┘  └──────────┘                                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SERVICE LAYER                                │
│                 (Business Logic)                                │
├─────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────┐        │
│  │           APK Analyzer Service                     │        │
│  │  • Metadata Extraction  • Hashing (MD5/SHA/SSDeep)│        │
│  │  • Permission Parsing   • Component Analysis       │        │
│  │  • URL Extraction       • Certificate Validation   │        │
│  │  • Manifest Analysis    • DEX Inspection           │        │
│  │  • Obfuscation Detection • String Analysis         │        │
│  └────────────────────────────────────────────────────┘        │
│  ┌────────────────────────────────────────────────────┐        │
│  │        Permission Analyzer Service                 │        │
│  │  • 50+ Permission Database                         │        │
│  │  • Risk Scoring (HIGH/MEDIUM/LOW)                  │        │
│  │  • Category Classification                         │        │
│  │  • Privacy Impact Assessment                       │        │
│  │  • Recommendation Generation                       │        │
│  └────────────────────────────────────────────────────┘        │
│  ┌────────────────────────────────────────────────────┐        │
│  │         Tracker Detector Service                   │        │
│  │  • 30+ SDK Signatures                              │        │
│  │  • Category Detection (Analytics/Ads/etc)          │        │
│  │  • Privacy Score Calculation                       │        │
│  │  • Company Information                             │        │
│  └────────────────────────────────────────────────────┘        │
│  ┌────────────────────────────────────────────────────┐        │
│  │          Risk Calculator Service                   │        │
│  │  • Multi-Factor Scoring (6 components)             │        │
│  │  • Weighted Risk Calculation                       │        │
│  │  • Risk Level Determination                        │        │
│  │  • Recommendation Engine                           │        │
│  └────────────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   SECURITY TOOLS LAYER                          │
│                  (External Libraries)                           │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │Androguard│  │  Magic   │  │  SSDeep  │  │  Crypto  │      │
│  │  (APK)   │  │ (Files)  │  │ (Fuzzy)  │  │  (Cert)  │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐                                    │
│  │  bcrypt  │  │   JWT    │                                    │
│  │  (Hash)  │  │ (Token)  │                                    │
│  └──────────┘  └──────────┘                                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE LAYER                               │
│                      (MongoDB)                                  │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  users   │  │  scans   │  │ reports  │  │inspections│     │
│  │Collection│  │Collection│  │Collection│  │Collection│      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐                                    │
│  │ trackers │  │   logs   │                                    │
│  │Collection│  │Collection│                                    │
│  └──────────┘  └──────────┘                                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    STORAGE LAYER                                │
│                   (File System)                                 │
├─────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────┐        │
│  │              uploads/                              │        │
│  │  • APK Files                                       │        │
│  │  • Temporary Analysis Files                        │        │
│  │  • Generated Reports                               │        │
│  └────────────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow - APK Upload & Analysis

```
┌──────────┐
│  User    │
│ Browser  │
└────┬─────┘
     │ 1. Upload APK
     ▼
┌─────────────────┐
│   Frontend      │
│  (index.html)   │
└────┬────────────┘
     │ 2. POST /api/scan/upload
     │    (multipart/form-data)
     ▼
┌─────────────────┐
│  Rate Limiter   │ ◄── Check request limit
└────┬────────────┘
     │ 3. Verify rate limit
     ▼
┌─────────────────┐
│  JWT Auth       │ ◄── Validate token
└────┬────────────┘
     │ 4. Authenticate user
     ▼
┌─────────────────┐
│  Scan Routes    │
│  (scan_routes)  │
└────┬────────────┘
     │ 5. Validate file
     │    • Check extension
     │    • Check size
     │    • Secure filename
     ▼
┌─────────────────┐
│  File System    │
│  Save APK       │
└────┬────────────┘
     │ 6. File saved
     ▼
┌─────────────────────────────────────────────┐
│         APK Analyzer Service                │
│  ┌─────────────────────────────────────┐   │
│  │ 1. Load APK with Androguard         │   │
│  │ 2. Extract metadata                 │   │
│  │ 3. Calculate hashes                 │   │
│  │ 4. Get file info                    │   │
│  │ 5. Extract permissions              │   │
│  │ 6. Extract components               │   │
│  │ 7. Extract URLs                     │   │
│  │ 8. Analyze certificate              │   │
│  │ 9. Check manifest issues            │   │
│  │ 10. Analyze DEX files               │   │
│  │ 11. Detect obfuscation              │   │
│  │ 12. Find suspicious strings         │   │
│  └─────────────────────────────────────┘   │
└────┬────────────────────────────────────────┘
     │ 7. Analysis complete
     ▼
┌─────────────────────────────────────────────┐
│      Permission Analyzer Service            │
│  ┌─────────────────────────────────────┐   │
│  │ 1. Categorize permissions           │   │
│  │ 2. Assign risk scores               │   │
│  │ 3. Calculate totals                 │   │
│  │ 4. Generate recommendations         │   │
│  └─────────────────────────────────────┘   │
└────┬────────────────────────────────────────┘
     │ 8. Permission analysis done
     ▼
┌─────────────────────────────────────────────┐
│       Tracker Detector Service              │
│  ┌─────────────────────────────────────┐   │
│  │ 1. Scan class names                 │   │
│  │ 2. Match against SDK database       │   │
│  │ 3. Identify trackers                │   │
│  │ 4. Calculate privacy scores         │   │
│  └─────────────────────────────────────┘   │
└────┬────────────────────────────────────────┘
     │ 9. Tracker detection done
     ▼
┌─────────────────────────────────────────────┐
│        Risk Calculator Service              │
│  ┌─────────────────────────────────────┐   │
│  │ 1. Score permissions (30%)          │   │
│  │ 2. Score trackers (25%)             │   │
│  │ 3. Score manifest (15%)             │   │
│  │ 4. Score certificates (10%)         │   │
│  │ 5. Score code analysis (10%)        │   │
│  │ 6. Score network (10%)              │   │
│  │ 7. Calculate weighted total         │   │
│  │ 8. Determine risk level             │   │
│  │ 9. Generate recommendations         │   │
│  └─────────────────────────────────────┘   │
└────┬────────────────────────────────────────┘
     │ 10. Risk calculation done
     ▼
┌─────────────────┐
│   MongoDB       │
│  Save Scan      │
│  Document       │
└────┬────────────┘
     │ 11. Scan saved
     ▼
┌─────────────────┐
│  Scan Routes    │
│  Return JSON    │
└────┬────────────┘
     │ 12. JSON response
     ▼
┌─────────────────┐
│   Frontend      │
│  Display        │
│  Results        │
└────┬────────────┘
     │ 13. Show to user
     ▼
┌──────────┐
│  User    │
│  Views   │
│  Results │
└──────────┘
```

## 🔐 Authentication Flow

```
┌──────────┐
│  User    │
└────┬─────┘
     │ 1. Enter credentials
     ▼
┌─────────────────┐
│  Login Form     │
│  (login.html)   │
└────┬────────────┘
     │ 2. POST /api/auth/login
     │    {email, password}
     ▼
┌─────────────────┐
│  Auth Routes    │
│  (auth_routes)  │
└────┬────────────┘
     │ 3. Validate input
     ▼
┌─────────────────┐
│   MongoDB       │
│  Find User      │
└────┬────────────┘
     │ 4. User found
     ▼
┌─────────────────┐
│    bcrypt       │
│  Verify Hash    │
└────┬────────────┘
     │ 5. Password correct
     ▼
┌─────────────────┐
│     JWT         │
│  Generate Token │
└────┬────────────┘
     │ 6. Token created
     ▼
┌─────────────────┐
│  Auth Routes    │
│  Return Token   │
└────┬────────────┘
     │ 7. {token, user}
     ▼
┌─────────────────┐
│   Frontend      │
│  Store Token    │
│  (localStorage) │
└────┬────────────┘
     │ 8. Token stored
     ▼
┌──────────┐
│  User    │
│ Logged In│
└──────────┘

     │ 9. Make API request
     ▼
┌─────────────────┐
│   Frontend      │
│  Add Header:    │
│  Authorization: │
│  Bearer <token> │
└────┬────────────┘
     │ 10. Request with token
     ▼
┌─────────────────┐
│  JWT Auth       │
│  Middleware     │
└────┬────────────┘
     │ 11. Decode token
     ▼
┌─────────────────┐
│   MongoDB       │
│  Find User      │
└────┬────────────┘
     │ 12. User verified
     ▼
┌─────────────────┐
│  Protected      │
│  Route Handler  │
└────┬────────────┘
     │ 13. Process request
     ▼
┌──────────┐
│  User    │
│ Receives │
│ Response │
└──────────┘
```

## 📊 Database Schema Relationships

```
┌─────────────────────────────────────────────────────────────┐
│                         users                               │
├─────────────────────────────────────────────────────────────┤
│  _id: ObjectId (PK)                                         │
│  name: String                                               │
│  email: String (unique)                                     │
│  password: Binary (bcrypt)                                  │
│  role: String ("user" | "admin")                            │
│  created_at: DateTime                                       │
│  last_login: DateTime                                       │
│  scan_count: Number                                         │
└────┬────────────────────────────────────────────────────────┘
     │ 1:N
     │
     ▼
┌─────────────────────────────────────────────────────────────┐
│                         scans                               │
├─────────────────────────────────────────────────────────────┤
│  _id: ObjectId (PK)                                         │
│  user_id: String (FK → users._id)                           │
│  file_name: String                                          │
│  file_path: String                                          │
│  scanned_at: DateTime                                       │
│  metadata: Object                                           │
│  permissions: Array                                         │
│  trackers: Array                                            │
│  risk: Object                                               │
└────┬────────────────────────────────────────────────────────┘
     │ 1:1
     │
     ▼
┌─────────────────────────────────────────────────────────────┐
│                        reports                              │
├─────────────────────────────────────────────────────────────┤
│  _id: ObjectId (PK)                                         │
│  scan_id: String (FK → scans._id)                           │
│  user_id: String (FK → users._id)                           │
│  generated_at: DateTime                                     │
│  app_name: String                                           │
│  risk_score: Number                                         │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      inspections                            │
├─────────────────────────────────────────────────────────────┤
│  _id: ObjectId (PK)                                         │
│  scan_id: String (FK → scans._id)                           │
│  user_id: String (FK → users._id)                           │
│  inspected_at: DateTime                                     │
│  security_analysis: Object                                  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                       trackers                              │
├─────────────────────────────────────────────────────────────┤
│  _id: ObjectId (PK)                                         │
│  name: String                                               │
│  package: String (unique)                                   │
│  company: String                                            │
│  category: String                                           │
│  privacy_score: Number                                      │
│  added_by: String (FK → users._id)                          │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                         logs                                │
├─────────────────────────────────────────────────────────────┤
│  _id: ObjectId (PK)                                         │
│  timestamp: DateTime                                        │
│  level: String                                              │
│  message: String                                            │
│  user_id: String (FK → users._id)                           │
└─────────────────────────────────────────────────────────────┘
```

## 🛡️ Security Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY LAYERS                          │
└─────────────────────────────────────────────────────────────┘

Layer 1: Network Security
├── CORS Configuration
├── Rate Limiting (100 req/hour)
└── HTTPS (Production)

Layer 2: Authentication & Authorization
├── JWT Token-Based Auth
├── bcrypt Password Hashing
├── Role-Based Access Control (RBAC)
└── Token Expiry (24 hours)

Layer 3: Input Validation
├── File Type Verification (magic bytes)
├── File Size Limits (100MB)
├── Email Validation (regex)
├── Password Strength Check
└── SQL Injection Prevention (MongoDB)

Layer 4: Data Security
├── Password Hashing (bcrypt, 12 rounds)
├── Sensitive Data Exclusion (passwords in responses)
├── File Path Sanitization
└── Secure Filename Generation

Layer 5: Analysis Security
├── APK Signature Verification
├── Certificate Validation
├── Malicious Pattern Detection
├── Obfuscation Detection
└── Suspicious String Identification

Layer 6: Operational Security
├── Error Handling (no stack traces in production)
├── Logging (audit trail)
├── File Cleanup (temp files)
└── Database Backups
```

## 🔄 Component Interaction Matrix

```
┌──────────┬──────┬──────┬────────┬────────┬──────┬─────────┐
│Component │ Auth │ Scan │ Report │ Admin  │ DB   │ Storage │
├──────────┼──────┼──────┼────────┼────────┼──────┼─────────┤
│ Auth     │  ●   │  →   │   →    │   →    │  ↔   │    -    │
│ Scan     │  ←   │  ●   │   →    │   ←    │  ↔   │    ↔    │
│ Report   │  ←   │  ←   │   ●    │   ←    │  ↔   │    →    │
│ Admin    │  ←   │  ←   │   ←    │   ●    │  ↔   │    -    │
│ DB       │  ↔   │  ↔   │   ↔    │   ↔    │  ●   │    -    │
│ Storage  │  -   │  ↔   │   ←    │   -    │  -   │    ●    │
└──────────┴──────┴──────┴────────┴────────┴──────┴─────────┘

Legend:
●  Self-interaction
→  Calls/Uses
←  Called by/Used by
↔  Bidirectional
-  No interaction
```

## 📈 Scalability Considerations

```
Current Architecture (Single Server)
┌─────────────────────────────────────┐
│  Flask App (Single Process)         │
│  ├── API Routes                     │
│  ├── Analysis Services              │
│  └── File Storage                   │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  MongoDB (Single Instance)          │
└─────────────────────────────────────┘

Future Scalable Architecture
┌─────────────────────────────────────┐
│  Load Balancer (Nginx)              │
└────┬────────────────────────────────┘
     │
     ├──► Flask App Instance 1
     ├──► Flask App Instance 2
     └──► Flask App Instance 3
              │
              ▼
     ┌────────────────────┐
     │  Redis (Cache)     │
     └────────────────────┘
              │
              ▼
     ┌────────────────────┐
     │  Celery Workers    │
     │  (Background Jobs) │
     └────────────────────┘
              │
              ▼
     ┌────────────────────┐
     │  MongoDB Cluster   │
     │  (Replica Set)     │
     └────────────────────┘
              │
              ▼
     ┌────────────────────┐
     │  S3/Object Storage │
     │  (APK Files)       │
     └────────────────────┘
```

---

**Architecture Version**: 2.0
**Last Updated**: April 15, 2026
**Status**: Production Ready ✅
