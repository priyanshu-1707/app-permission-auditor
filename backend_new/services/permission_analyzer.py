"""
Permission Risk Analyzer
Analyzes Android permissions and assigns risk scores
"""

class PermissionAnalyzer:
    """Analyze permissions and calculate risk scores"""
    
    # Permission risk database
    PERMISSION_RISKS = {
        # HIGH RISK - Privacy invasive
        "ACCESS_FINE_LOCATION": {
            "risk": "HIGH",
            "score": 9,
            "category": "Location",
            "description": "Precise GPS location tracking",
            "privacy_impact": "Can track exact user location"
        },
        "ACCESS_COARSE_LOCATION": {
            "risk": "HIGH",
            "score": 7,
            "category": "Location",
            "description": "Approximate location from network",
            "privacy_impact": "Can determine general user location"
        },
        "READ_CONTACTS": {
            "risk": "HIGH",
            "score": 8,
            "category": "Contacts",
            "description": "Read contact list",
            "privacy_impact": "Access to all contacts and relationships"
        },
        "WRITE_CONTACTS": {
            "risk": "HIGH",
            "score": 7,
            "category": "Contacts",
            "description": "Modify contacts",
            "privacy_impact": "Can add/modify/delete contacts"
        },
        "READ_CALL_LOG": {
            "risk": "HIGH",
            "score": 9,
            "category": "Phone",
            "description": "Read call history",
            "privacy_impact": "Access to all call records"
        },
        "WRITE_CALL_LOG": {
            "risk": "HIGH",
            "score": 8,
            "category": "Phone",
            "description": "Modify call history",
            "privacy_impact": "Can manipulate call records"
        },
        "READ_SMS": {
            "risk": "HIGH",
            "score": 9,
            "category": "SMS",
            "description": "Read text messages",
            "privacy_impact": "Access to all SMS messages"
        },
        "SEND_SMS": {
            "risk": "HIGH",
            "score": 8,
            "category": "SMS",
            "description": "Send text messages",
            "privacy_impact": "Can send SMS without user knowledge"
        },
        "RECEIVE_SMS": {
            "risk": "HIGH",
            "score": 7,
            "category": "SMS",
            "description": "Receive text messages",
            "privacy_impact": "Can intercept incoming SMS"
        },
        "CAMERA": {
            "risk": "HIGH",
            "score": 8,
            "category": "Camera",
            "description": "Access camera",
            "privacy_impact": "Can take photos/videos without consent"
        },
        "RECORD_AUDIO": {
            "risk": "HIGH",
            "score": 9,
            "category": "Microphone",
            "description": "Record audio",
            "privacy_impact": "Can record conversations"
        },
        "READ_CALENDAR": {
            "risk": "HIGH",
            "score": 7,
            "category": "Calendar",
            "description": "Read calendar events",
            "privacy_impact": "Access to schedule and appointments"
        },
        "WRITE_CALENDAR": {
            "risk": "HIGH",
            "score": 6,
            "category": "Calendar",
            "description": "Modify calendar",
            "privacy_impact": "Can add/modify calendar events"
        },
        "GET_ACCOUNTS": {
            "risk": "HIGH",
            "score": 7,
            "category": "Accounts",
            "description": "Access device accounts",
            "privacy_impact": "Can see all account information"
        },
        "READ_PHONE_STATE": {
            "risk": "HIGH",
            "score": 8,
            "category": "Phone",
            "description": "Read phone state and identity",
            "privacy_impact": "Access to IMEI, phone number, etc."
        },
        
        # MEDIUM RISK
        "ACCESS_WIFI_STATE": {
            "risk": "MEDIUM",
            "score": 5,
            "category": "Network",
            "description": "View WiFi connections",
            "privacy_impact": "Can see WiFi network names"
        },
        "CHANGE_WIFI_STATE": {
            "risk": "MEDIUM",
            "score": 6,
            "category": "Network",
            "description": "Change WiFi state",
            "privacy_impact": "Can connect/disconnect WiFi"
        },
        "BLUETOOTH": {
            "risk": "MEDIUM",
            "score": 5,
            "category": "Bluetooth",
            "description": "Pair with Bluetooth devices",
            "privacy_impact": "Can connect to nearby devices"
        },
        "BLUETOOTH_ADMIN": {
            "risk": "MEDIUM",
            "score": 6,
            "category": "Bluetooth",
            "description": "Discover and pair Bluetooth devices",
            "privacy_impact": "Can scan for nearby devices"
        },
        "READ_EXTERNAL_STORAGE": {
            "risk": "MEDIUM",
            "score": 6,
            "category": "Storage",
            "description": "Read external storage",
            "privacy_impact": "Access to files and photos"
        },
        "WRITE_EXTERNAL_STORAGE": {
            "risk": "MEDIUM",
            "score": 5,
            "category": "Storage",
            "description": "Write to external storage",
            "privacy_impact": "Can create/modify files"
        },
        "MODIFY_AUDIO_SETTINGS": {
            "risk": "MEDIUM",
            "score": 4,
            "category": "Audio",
            "description": "Modify audio settings",
            "privacy_impact": "Can change volume and audio routing"
        },
        "CALL_PHONE": {
            "risk": "MEDIUM",
            "score": 7,
            "category": "Phone",
            "description": "Initiate phone calls",
            "privacy_impact": "Can make calls without user interaction"
        },
        "USE_SIP": {
            "risk": "MEDIUM",
            "score": 5,
            "category": "Phone",
            "description": "Use SIP service",
            "privacy_impact": "Can make internet calls"
        },
        "PROCESS_OUTGOING_CALLS": {
            "risk": "MEDIUM",
            "score": 6,
            "category": "Phone",
            "description": "Monitor outgoing calls",
            "privacy_impact": "Can see and redirect calls"
        },
        
        # LOW RISK
        "INTERNET": {
            "risk": "LOW",
            "score": 3,
            "category": "Network",
            "description": "Full network access",
            "privacy_impact": "Can send/receive data over internet"
        },
        "ACCESS_NETWORK_STATE": {
            "risk": "LOW",
            "score": 2,
            "category": "Network",
            "description": "View network connections",
            "privacy_impact": "Can check network connectivity"
        },
        "CHANGE_NETWORK_STATE": {
            "risk": "LOW",
            "score": 3,
            "category": "Network",
            "description": "Change network connectivity",
            "privacy_impact": "Can enable/disable network"
        },
        "VIBRATE": {
            "risk": "LOW",
            "score": 1,
            "category": "Device",
            "description": "Control vibration",
            "privacy_impact": "Minimal privacy impact"
        },
        "WAKE_LOCK": {
            "risk": "LOW",
            "score": 2,
            "category": "Device",
            "description": "Prevent phone from sleeping",
            "privacy_impact": "Can drain battery"
        },
        "RECEIVE_BOOT_COMPLETED": {
            "risk": "LOW",
            "score": 3,
            "category": "System",
            "description": "Run at startup",
            "privacy_impact": "Can start automatically"
        },
        "FOREGROUND_SERVICE": {
            "risk": "LOW",
            "score": 2,
            "category": "System",
            "description": "Run foreground service",
            "privacy_impact": "Can run persistent services"
        },
        "REQUEST_INSTALL_PACKAGES": {
            "risk": "MEDIUM",
            "score": 6,
            "category": "System",
            "description": "Install packages",
            "privacy_impact": "Can install other apps"
        },
        "SYSTEM_ALERT_WINDOW": {
            "risk": "MEDIUM",
            "score": 5,
            "category": "Display",
            "description": "Display over other apps",
            "privacy_impact": "Can overlay other apps"
        }
    }
    
    @classmethod
    def analyze_permissions(cls, permissions):
        """Analyze list of permissions and return detailed risk assessment"""
        results = {
            "total": len(permissions),
            "high_risk": [],
            "medium_risk": [],
            "low_risk": [],
            "unknown": [],
            "categories": {},
            "total_score": 0,
            "average_score": 0
        }
        
        for perm in permissions:
            # Extract permission name (remove android.permission. prefix)
            perm_name = perm.get("name", perm) if isinstance(perm, dict) else perm
            short_name = perm_name.split('.')[-1]
            
            # Get risk info
            risk_info = cls.PERMISSION_RISKS.get(short_name, {
                "risk": "UNKNOWN",
                "score": 3,
                "category": "Other",
                "description": "Unknown permission",
                "privacy_impact": "Impact unknown"
            })
            
            # Create permission object
            perm_obj = {
                "name": perm_name,
                "short_name": short_name,
                "risk": risk_info["risk"],
                "score": risk_info["score"],
                "category": risk_info["category"],
                "description": risk_info["description"],
                "privacy_impact": risk_info["privacy_impact"]
            }
            
            # Categorize by risk level
            if risk_info["risk"] == "HIGH":
                results["high_risk"].append(perm_obj)
            elif risk_info["risk"] == "MEDIUM":
                results["medium_risk"].append(perm_obj)
            elif risk_info["risk"] == "LOW":
                results["low_risk"].append(perm_obj)
            else:
                results["unknown"].append(perm_obj)
            
            # Count by category
            category = risk_info["category"]
            if category not in results["categories"]:
                results["categories"][category] = 0
            results["categories"][category] += 1
            
            # Add to total score
            results["total_score"] += risk_info["score"]
        
        # Calculate average score
        if len(permissions) > 0:
            results["average_score"] = round(results["total_score"] / len(permissions), 2)
        
        return results
    
    @classmethod
    def get_permission_recommendations(cls, permissions):
        """Generate recommendations based on permissions"""
        recommendations = []
        
        perm_analysis = cls.analyze_permissions(permissions)
        
        # Check for high-risk permissions
        if len(perm_analysis["high_risk"]) > 5:
            recommendations.append({
                "severity": "HIGH",
                "title": "Excessive High-Risk Permissions",
                "description": f"App requests {len(perm_analysis['high_risk'])} high-risk permissions. Review if all are necessary.",
                "action": "Consider if app functionality justifies these permissions"
            })
        
        # Check for location tracking
        location_perms = [p for p in perm_analysis["high_risk"] 
                         if p["category"] == "Location"]
        if location_perms:
            recommendations.append({
                "severity": "HIGH",
                "title": "Location Tracking",
                "description": "App can track your location",
                "action": "Only grant if app requires location features"
            })
        
        # Check for SMS access
        sms_perms = [p for p in perm_analysis["high_risk"] 
                    if p["category"] == "SMS"]
        if sms_perms:
            recommendations.append({
                "severity": "HIGH",
                "title": "SMS Access",
                "description": "App can read/send text messages",
                "action": "Be cautious - can access sensitive information"
            })
        
        # Check for contacts access
        contact_perms = [p for p in perm_analysis["high_risk"] 
                        if p["category"] == "Contacts"]
        if contact_perms:
            recommendations.append({
                "severity": "MEDIUM",
                "title": "Contacts Access",
                "description": "App can access your contacts",
                "action": "Verify app needs contact information"
            })
        
        return recommendations
