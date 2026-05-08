"""
Tracker Detection Service
Detects tracking SDKs and analytics libraries in APK files
"""

import re

class TrackerDetector:
    """Detect tracking SDKs and analytics libraries"""
    
    # Comprehensive tracker database
    TRACKER_DATABASE = {
        # Analytics
        "com.google.android.gms.analytics": {
            "name": "Google Analytics",
            "company": "Google LLC",
            "category": "Analytics",
            "website": "https://analytics.google.com",
            "privacy_score": 6
        },
        "com.google.firebase.analytics": {
            "name": "Firebase Analytics",
            "company": "Google LLC",
            "category": "Analytics",
            "website": "https://firebase.google.com",
            "privacy_score": 6
        },
        "com.facebook.analytics": {
            "name": "Facebook Analytics",
            "company": "Meta Platforms",
            "category": "Analytics",
            "website": "https://facebook.com",
            "privacy_score": 8
        },
        "com.mixpanel.android": {
            "name": "Mixpanel",
            "company": "Mixpanel Inc",
            "category": "Analytics",
            "website": "https://mixpanel.com",
            "privacy_score": 5
        },
        "com.amplitude.api": {
            "name": "Amplitude",
            "company": "Amplitude Inc",
            "category": "Analytics",
            "website": "https://amplitude.com",
            "privacy_score": 5
        },
        
        # Advertising
        "com.google.android.gms.ads": {
            "name": "Google AdMob",
            "company": "Google LLC",
            "category": "Advertising",
            "website": "https://admob.google.com",
            "privacy_score": 7
        },
        "com.facebook.ads": {
            "name": "Facebook Ads",
            "company": "Meta Platforms",
            "category": "Advertising",
            "website": "https://facebook.com",
            "privacy_score": 8
        },
        "com.applovin": {
            "name": "AppLovin",
            "company": "AppLovin Corporation",
            "category": "Advertising",
            "website": "https://applovin.com",
            "privacy_score": 7
        },
        "com.unity3d.ads": {
            "name": "Unity Ads",
            "company": "Unity Technologies",
            "category": "Advertising",
            "website": "https://unity.com",
            "privacy_score": 6
        },
        "com.mopub": {
            "name": "MoPub",
            "company": "Twitter Inc",
            "category": "Advertising",
            "website": "https://mopub.com",
            "privacy_score": 7
        },
        
        # Crash Reporting
        "com.crashlytics": {
            "name": "Crashlytics",
            "company": "Google LLC",
            "category": "Crash Reporting",
            "website": "https://firebase.google.com/products/crashlytics",
            "privacy_score": 3
        },
        "com.bugsnag": {
            "name": "Bugsnag",
            "company": "Bugsnag Inc",
            "category": "Crash Reporting",
            "website": "https://bugsnag.com",
            "privacy_score": 3
        },
        "io.sentry": {
            "name": "Sentry",
            "company": "Sentry",
            "category": "Crash Reporting",
            "website": "https://sentry.io",
            "privacy_score": 3
        },
        
        # Location Tracking
        "com.google.android.gms.location": {
            "name": "Google Location Services",
            "company": "Google LLC",
            "category": "Location",
            "website": "https://developers.google.com/location-context",
            "privacy_score": 8
        },
        "com.mapbox": {
            "name": "Mapbox",
            "company": "Mapbox Inc",
            "category": "Location",
            "website": "https://mapbox.com",
            "privacy_score": 6
        },
        
        # Social Media
        "com.facebook.sdk": {
            "name": "Facebook SDK",
            "company": "Meta Platforms",
            "category": "Social Media",
            "website": "https://developers.facebook.com",
            "privacy_score": 8
        },
        "com.twitter.sdk": {
            "name": "Twitter SDK",
            "company": "Twitter Inc",
            "category": "Social Media",
            "website": "https://developer.twitter.com",
            "privacy_score": 7
        },
        "com.linkedin.sdk": {
            "name": "LinkedIn SDK",
            "company": "LinkedIn Corporation",
            "category": "Social Media",
            "website": "https://developer.linkedin.com",
            "privacy_score": 6
        },
        
        # Payment
        "com.stripe.android": {
            "name": "Stripe",
            "company": "Stripe Inc",
            "category": "Payment",
            "website": "https://stripe.com",
            "privacy_score": 4
        },
        "com.paypal.android": {
            "name": "PayPal",
            "company": "PayPal Holdings",
            "category": "Payment",
            "website": "https://paypal.com",
            "privacy_score": 4
        },
        
        # Push Notifications
        "com.google.firebase.messaging": {
            "name": "Firebase Cloud Messaging",
            "company": "Google LLC",
            "category": "Push Notifications",
            "website": "https://firebase.google.com/products/cloud-messaging",
            "privacy_score": 5
        },
        "com.onesignal": {
            "name": "OneSignal",
            "company": "OneSignal Inc",
            "category": "Push Notifications",
            "website": "https://onesignal.com",
            "privacy_score": 6
        },
        
        # Attribution
        "com.appsflyer": {
            "name": "AppsFlyer",
            "company": "AppsFlyer Ltd",
            "category": "Attribution",
            "website": "https://appsflyer.com",
            "privacy_score": 7
        },
        "com.adjust.sdk": {
            "name": "Adjust",
            "company": "Adjust GmbH",
            "category": "Attribution",
            "website": "https://adjust.com",
            "privacy_score": 7
        },
        "io.branch.sdk": {
            "name": "Branch",
            "company": "Branch Metrics",
            "category": "Attribution",
            "website": "https://branch.io",
            "privacy_score": 6
        }
    }
    
    @classmethod
    def detect_trackers(cls, apk_obj):
        """Detect trackers in APK"""
        detected_trackers = []
        
        try:
            # Get all classes from APK
            classes = apk_obj.get_classes()
            
            # Check each class against tracker database
            for class_name in classes:
                for tracker_package, tracker_info in cls.TRACKER_DATABASE.items():
                    if tracker_package in class_name:
                        # Avoid duplicates
                        if not any(t["name"] == tracker_info["name"] for t in detected_trackers):
                            detected_trackers.append({
                                "name": tracker_info["name"],
                                "company": tracker_info["company"],
                                "category": tracker_info["category"],
                                "website": tracker_info["website"],
                                "privacy_score": tracker_info["privacy_score"],
                                "package": tracker_package
                            })
        except Exception as e:
            print(f"Error detecting trackers: {e}")
        
        return detected_trackers
    
    @classmethod
    def analyze_tracker_risk(cls, trackers):
        """Analyze overall tracker risk"""
        if not trackers:
            return {
                "total_trackers": 0,
                "risk_level": "LOW",
                "risk_score": 0,
                "categories": {},
                "recommendations": ["No trackers detected"]
            }
        
        total_score = sum(t["privacy_score"] for t in trackers)
        avg_score = total_score / len(trackers)
        
        # Categorize trackers
        categories = {}
        for tracker in trackers:
            cat = tracker["category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(tracker["name"])
        
        # Determine risk level
        if avg_score >= 7 or len(trackers) >= 10:
            risk_level = "HIGH"
        elif avg_score >= 5 or len(trackers) >= 5:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"
        
        # Generate recommendations
        recommendations = []
        if len(trackers) > 10:
            recommendations.append("Excessive number of trackers detected")
        if any(t["category"] == "Advertising" for t in trackers):
            recommendations.append("Contains advertising trackers that may collect user data")
        if any(t["category"] == "Location" for t in trackers):
            recommendations.append("Contains location tracking capabilities")
        if any(t["privacy_score"] >= 8 for t in trackers):
            recommendations.append("Contains high-risk tracking SDKs")
        
        return {
            "total_trackers": len(trackers),
            "risk_level": risk_level,
            "risk_score": round(avg_score, 2),
            "categories": categories,
            "recommendations": recommendations if recommendations else ["Standard tracking detected"]
        }
