"""
Risk Score Calculator
Calculates overall risk score based on multiple factors
"""

class RiskCalculator:
    """Calculate comprehensive risk score for APK"""
    
    # Weight factors for different risk components
    WEIGHTS = {
        "permissions": 0.30,      # 30% weight
        "trackers": 0.25,         # 25% weight
        "manifest": 0.15,         # 15% weight
        "certificates": 0.10,     # 10% weight
        "code_analysis": 0.10,    # 10% weight
        "network": 0.10           # 10% weight
    }
    
    @classmethod
    def calculate_risk_score(cls, analysis_data):
        """Calculate overall risk score (0-10)"""
        
        scores = {
            "permissions": cls._score_permissions(analysis_data.get("permissions", {})),
            "trackers": cls._score_trackers(analysis_data.get("trackers", [])),
            "manifest": cls._score_manifest(analysis_data.get("manifest_issues", [])),
            "certificates": cls._score_certificates(analysis_data.get("certificates", {})),
            "code_analysis": cls._score_code(analysis_data),
            "network": cls._score_network(analysis_data.get("urls", []))
        }
        
        # Calculate weighted score
        total_score = sum(
            scores[component] * cls.WEIGHTS[component]
            for component in scores
        )
        
        # Normalize to 0-10 scale
        final_score = min(10, max(0, total_score))
        
        # Determine risk level
        if final_score >= 7:
            risk_level = "HIGH"
        elif final_score >= 4:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"
        
        return {
            "score": round(final_score, 1),
            "level": risk_level,
            "component_scores": scores,
            "recommendation": cls._generate_recommendation(final_score, scores),
            "details": cls._generate_details(scores, analysis_data)
        }
    
    @classmethod
    def _score_permissions(cls, perm_analysis):
        """Score based on permissions (0-10)"""
        if not perm_analysis:
            return 3
        
        high_risk_count = len(perm_analysis.get("high_risk", []))
        medium_risk_count = len(perm_analysis.get("medium_risk", []))
        total_count = perm_analysis.get("total", 0)
        
        # Base score on high-risk permissions
        score = min(10, high_risk_count * 0.8)
        
        # Add medium-risk contribution
        score += min(3, medium_risk_count * 0.3)
        
        # Penalty for excessive permissions
        if total_count > 20:
            score += 1
        if total_count > 30:
            score += 1
        
        return min(10, score)
    
    @classmethod
    def _score_trackers(cls, trackers):
        """Score based on trackers (0-10)"""
        if not trackers:
            return 0
        
        tracker_count = len(trackers)
        avg_privacy_score = sum(t.get("privacy_score", 5) for t in trackers) / tracker_count
        
        # Base score on number and privacy impact
        score = min(10, tracker_count * 0.5 + avg_privacy_score * 0.3)
        
        # Penalty for high-risk trackers
        high_risk_trackers = [t for t in trackers if t.get("privacy_score", 0) >= 8]
        score += len(high_risk_trackers) * 0.5
        
        return min(10, score)
    
    @classmethod
    def _score_manifest(cls, manifest_issues):
        """Score based on manifest security issues (0-10)"""
        if not manifest_issues:
            return 0
        
        score = 0
        for issue in manifest_issues:
            if issue.get("severity") == "HIGH":
                score += 3
            elif issue.get("severity") == "MEDIUM":
                score += 1.5
            else:
                score += 0.5
        
        return min(10, score)
    
    @classmethod
    def _score_certificates(cls, cert_info):
        """Score based on certificate info (0-10)"""
        if not cert_info or "error" in cert_info:
            return 5  # Unknown = medium risk
        
        score = 0
        
        # Check if self-signed (common for malware)
        subject = cert_info.get("subject", "")
        issuer = cert_info.get("issuer", "")
        if subject == issuer:
            score += 3
        
        # Check certificate validity
        try:
            from datetime import datetime
            not_after = datetime.fromisoformat(cert_info.get("not_after", ""))
            if not_after < datetime.now():
                score += 5  # Expired certificate
        except:
            pass
        
        return min(10, score)
    
    @classmethod
    def _score_code(cls, analysis_data):
        """Score based on code analysis (0-10)"""
        score = 0
        
        # Check for obfuscation
        obfuscation = analysis_data.get("obfuscation", {})
        if obfuscation.get("confidence") == "HIGH":
            score += 2
        
        # Check for suspicious strings
        suspicious_strings = analysis_data.get("suspicious_strings", [])
        score += min(3, len(suspicious_strings) * 0.2)
        
        # Check for native code
        native_code = analysis_data.get("native_code", [])
        if len(native_code) > 5:
            score += 1
        
        return min(10, score)
    
    @classmethod
    def _score_network(cls, urls):
        """Score based on network connections (0-10)"""
        if not urls:
            return 0
        
        score = 0
        
        # Check for HTTP (non-HTTPS) URLs
        http_urls = [url for url in urls if url.startswith("http://")]
        score += min(3, len(http_urls) * 0.5)
        
        # Check for suspicious domains
        suspicious_keywords = ["ad", "track", "analytics", "metric", "telemetry"]
        for url in urls:
            if any(keyword in url.lower() for keyword in suspicious_keywords):
                score += 0.3
        
        return min(10, score)
    
    @classmethod
    def _generate_recommendation(cls, score, component_scores):
        """Generate recommendation based on score"""
        if score >= 8:
            return "HIGH RISK: This app poses significant privacy and security risks. Avoid installation unless from a trusted source."
        elif score >= 6:
            return "MEDIUM-HIGH RISK: This app has concerning privacy practices. Review permissions carefully before installation."
        elif score >= 4:
            return "MEDIUM RISK: This app has some privacy concerns. Grant only necessary permissions."
        elif score >= 2:
            return "LOW-MEDIUM RISK: This app has minimal privacy concerns. Generally safe to use."
        else:
            return "LOW RISK: This app appears to have good privacy practices."
    
    @classmethod
    def _generate_details(cls, scores, analysis_data):
        """Generate detailed risk breakdown"""
        details = []
        
        # Permission details
        if scores["permissions"] >= 6:
            perm_count = analysis_data.get("permissions", {}).get("total", 0)
            high_risk = len(analysis_data.get("permissions", {}).get("high_risk", []))
            details.append(f"Requests {perm_count} permissions including {high_risk} high-risk permissions")
        
        # Tracker details
        if scores["trackers"] >= 5:
            tracker_count = len(analysis_data.get("trackers", []))
            details.append(f"Contains {tracker_count} tracking SDKs")
        
        # Manifest details
        manifest_issues = analysis_data.get("manifest_issues", [])
        if manifest_issues:
            high_issues = [i for i in manifest_issues if i.get("severity") == "HIGH"]
            if high_issues:
                details.append(f"Has {len(high_issues)} high-severity security issues")
        
        # Network details
        urls = analysis_data.get("urls", [])
        http_urls = [u for u in urls if u.startswith("http://")]
        if http_urls:
            details.append(f"Uses {len(http_urls)} unencrypted HTTP connections")
        
        return details if details else ["No significant issues detected"]
