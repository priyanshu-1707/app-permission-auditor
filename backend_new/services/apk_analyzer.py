"""
APK Analyzer Service
Uses Androguard and security tools for comprehensive APK analysis
"""

import os
import hashlib
try:
    import ssdeep
    HAS_SSDEEP = True
except ImportError:
    HAS_SSDEEP = False

try:
    import magic
    HAS_MAGIC = True
except ImportError:
    HAS_MAGIC = False

from androguard.core.apk import APK
from androguard.core.dex import DEX
import zipfile
import re
from datetime import datetime

class APKAnalyzer:
    """Comprehensive APK analysis using security tools"""
    
    def __init__(self, apk_path):
        self.apk_path = apk_path
        self.apk = None
        self.analysis = None
        self.results = {}
        
    def analyze(self):
        """Perform complete APK analysis"""
        try:
            # Load APK
            self.apk = APK(self.apk_path)
            
            # Perform all analyses
            self.results = {
                "metadata": self._extract_metadata(),
                "hashes": self._calculate_hashes(),
                "file_info": self._get_file_info(),
                "permissions": self._extract_permissions(),
                "activities": self._extract_activities(),
                "services": self._extract_services(),
                "receivers": self._extract_receivers(),
                "providers": self._extract_providers(),
                "libraries": self._extract_libraries(),
                "urls": self._extract_urls(),
                "strings": self._extract_suspicious_strings(),
                "certificates": self._extract_certificate_info(),
                "manifest": self._analyze_manifest(),
                "dex_info": self._analyze_dex(),
                "native_code": self._check_native_code(),
                "obfuscation": self._detect_obfuscation()
            }
            
            return {"success": True, "data": self.results}
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _extract_metadata(self):
        """Extract basic APK metadata"""
        return {
            "app_name": self.apk.get_app_name(),
            "package": self.apk.get_package(),
            "version_name": self.apk.get_androidversion_name(),
            "version_code": self.apk.get_androidversion_code(),
            "min_sdk": self.apk.get_min_sdk_version(),
            "target_sdk": self.apk.get_target_sdk_version(),
            "max_sdk": self.apk.get_max_sdk_version(),
            "is_signed": self.apk.is_signed(),
            "is_valid": self.apk.is_valid_APK()
        }
    
    def _calculate_hashes(self):
        """Calculate file hashes for integrity verification"""
        hashes = {}
        
        with open(self.apk_path, 'rb') as f:
            data = f.read()
            hashes['md5'] = hashlib.md5(data).hexdigest()
            hashes['sha1'] = hashlib.sha1(data).hexdigest()
            hashes['sha256'] = hashlib.sha256(data).hexdigest()
            
            # Fuzzy hash for similarity detection
            if HAS_SSDEEP:
                try:
                    hashes['ssdeep'] = ssdeep.hash(data)
                except:
                    hashes['ssdeep'] = None
            else:
                hashes['ssdeep'] = None
        
        return hashes
    
    def _get_file_info(self):
        """Get file information using python-magic"""
        file_size = os.path.getsize(self.apk_path)
        
        if HAS_MAGIC:
            try:
                mime_type = magic.from_file(self.apk_path, mime=True)
                file_type = magic.from_file(self.apk_path)
            except:
                mime_type = "application/vnd.android.package-archive"
                file_type = "Android application package"
        else:
            mime_type = "application/vnd.android.package-archive"
            file_type = "Android application package"
        
        return {
            "size": file_size,
            "size_mb": round(file_size / (1024 * 1024), 2),
            "mime_type": mime_type,
            "file_type": file_type
        }
    
    def _extract_permissions(self):
        """Extract all permissions"""
        permissions = self.apk.get_permissions()
        return [{"name": perm, "type": "requested"} for perm in permissions]
    
    def _extract_activities(self):
        """Extract all activities"""
        activities = self.apk.get_activities()
        return [{"name": act, "exported": self._is_exported(act, "activity")} 
                for act in activities]
    
    def _extract_services(self):
        """Extract all services"""
        services = self.apk.get_services()
        return [{"name": svc, "exported": self._is_exported(svc, "service")} 
                for svc in services]
    
    def _extract_receivers(self):
        """Extract all broadcast receivers"""
        receivers = self.apk.get_receivers()
        return [{"name": rcv, "exported": self._is_exported(rcv, "receiver")} 
                for rcv in receivers]
    
    def _extract_providers(self):
        """Extract all content providers"""
        providers = self.apk.get_providers()
        return [{"name": prv, "exported": self._is_exported(prv, "provider")} 
                for prv in providers]
    
    def _is_exported(self, component, component_type):
        """Check if component is exported"""
        try:
            manifest = self.apk.get_android_manifest_xml()
            # Simple check - in production, parse XML properly
            return "exported=\"true\"" in str(manifest)
        except:
            return False
    
    def _extract_libraries(self):
        """Extract third-party libraries"""
        libraries = []
        try:
            files = self.apk.get_files()
            for file in files:
                if file.endswith('.so'):
                    libraries.append({
                        "name": os.path.basename(file),
                        "path": file,
                        "type": "native"
                    })
        except:
            pass
        return libraries
    
    def _extract_urls(self):
        """Extract URLs from APK"""
        urls = []
        url_pattern = re.compile(
            r'https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)'
        )
        
        try:
            # Extract from strings
            for string in self.apk.get_all_strings():
                matches = url_pattern.findall(string)
                urls.extend(matches)
            
            # Remove duplicates
            urls = list(set(urls))[:50]  # Limit to 50 URLs
        except:
            pass
        
        return urls
    
    def _extract_suspicious_strings(self):
        """Extract potentially suspicious strings"""
        suspicious_keywords = [
            'password', 'token', 'api_key', 'secret', 'credential',
            'root', 'su', 'superuser', 'xposed', 'frida',
            'encrypt', 'decrypt', 'cipher', 'crypto',
            'shell', 'exec', 'runtime', 'process'
        ]
        
        suspicious_strings = []
        try:
            all_strings = self.apk.get_all_strings()
            for string in all_strings:
                string_lower = string.lower()
                for keyword in suspicious_keywords:
                    if keyword in string_lower and len(string) < 100:
                        suspicious_strings.append({
                            "string": string,
                            "keyword": keyword
                        })
                        break
                
                if len(suspicious_strings) >= 20:
                    break
        except:
            pass
        
        return suspicious_strings
    
    def _extract_certificate_info(self):
        """Extract certificate information"""
        try:
            cert = self.apk.get_certificate_der(self.apk.get_signature_names()[0])
            from cryptography import x509
            from cryptography.hazmat.backends import default_backend
            
            cert_obj = x509.load_der_x509_certificate(cert, default_backend())
            
            return {
                "subject": str(cert_obj.subject),
                "issuer": str(cert_obj.issuer),
                "serial_number": str(cert_obj.serial_number),
                "not_before": cert_obj.not_valid_before.isoformat(),
                "not_after": cert_obj.not_valid_after.isoformat(),
                "signature_algorithm": cert_obj.signature_algorithm_oid._name
            }
        except:
            return {"error": "Could not extract certificate info"}
    
    def _analyze_manifest(self):
        """Analyze AndroidManifest.xml for security issues"""
        issues = []
        
        try:
            manifest_xml = self.apk.get_android_manifest_xml()
            manifest_str = str(manifest_xml)
            
            # Check for debuggable flag
            if 'android:debuggable="true"' in manifest_str:
                issues.append({
                    "severity": "HIGH",
                    "issue": "App is debuggable",
                    "description": "Debuggable apps can be inspected and modified"
                })
            
            # Check for backup allowed
            if 'android:allowBackup="true"' in manifest_str:
                issues.append({
                    "severity": "MEDIUM",
                    "issue": "Backup is allowed",
                    "description": "App data can be backed up and restored"
                })
            
            # Check for cleartext traffic
            if 'android:usesCleartextTraffic="true"' in manifest_str:
                issues.append({
                    "severity": "HIGH",
                    "issue": "Cleartext traffic allowed",
                    "description": "App can use unencrypted HTTP connections"
                })
        except:
            pass
        
        return issues
    
    def _analyze_dex(self):
        """Analyze DEX files"""
        dex_info = []
        
        try:
            dex_files = [f for f in self.apk.get_files() if f.endswith('.dex')]
            
            for dex_file in dex_files:
                dex_data = self.apk.get_file(dex_file)
                dex_info.append({
                    "name": dex_file,
                    "size": len(dex_data),
                    "sha256": hashlib.sha256(dex_data).hexdigest()
                })
        except:
            pass
        
        return dex_info
    
    def _check_native_code(self):
        """Check for native code (JNI libraries)"""
        native_libs = []
        
        try:
            files = self.apk.get_files()
            lib_pattern = re.compile(r'lib/([^/]+)/(.+\.so)$')
            
            for file in files:
                match = lib_pattern.match(file)
                if match:
                    arch, lib_name = match.groups()
                    native_libs.append({
                        "architecture": arch,
                        "library": lib_name,
                        "path": file
                    })
        except:
            pass
        
        return native_libs
    
    def _detect_obfuscation(self):
        """Detect code obfuscation"""
        indicators = {
            "proguard": False,
            "dexguard": False,
            "custom": False,
            "confidence": "LOW"
        }
        
        try:
            # Check for ProGuard mapping file
            files = self.apk.get_files()
            if 'proguard-project.txt' in files or 'proguard.cfg' in files:
                indicators["proguard"] = True
                indicators["confidence"] = "HIGH"
            
            # Check for short class names (common in obfuscation)
            short_name_count = 0
            for cls in self.apk.get_classes():
                class_name = cls.split('/')[-1]
                if len(class_name) <= 2:
                    short_name_count += 1
            
            if short_name_count > 10:
                indicators["custom"] = True
                indicators["confidence"] = "MEDIUM"
        except:
            pass
        
        return indicators
