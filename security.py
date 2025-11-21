"""
Simplified Security Checks Module
"""
import os
import psutil
import hashlib
import subprocess
from datetime import datetime

class SecurityChecker:
    """Simple security checks"""
    
    def check_firewall(self):
        """Check if firewall is active"""
        try:
            result = subprocess.run(['ufw', 'status'], capture_output=True, text=True)
            active = 'active' in result.stdout.lower()
            return {
                "status": "✅ Active" if active else "⚠️ Inactive",
                "passed": active,
                "details": result.stdout[:200]
            }
        except:
            return {"status": "❓ Unknown", "passed": False, "details": "Cannot check firewall"}
    
    def check_users(self):
        """Check user accounts"""
        try:
            with open('/etc/passwd', 'r') as f:
                users = [line.split(':')[0] for line in f if not line.startswith('#')]
            
            return {
                "status": f"✅ {len(users)} users found",
                "passed": True,
                "details": f"Total users: {len(users)}"
            }
        except:
            return {"status": "❓ Unknown", "passed": False, "details": "Cannot read users"}
    
    def check_disk_space(self):
        """Check disk space"""
        usage = psutil.disk_usage('/')
        percent = usage.percent
        passed = percent < 80
        
        return {
            "status": f"{'✅' if passed else '⚠️'} {percent:.1f}% used",
            "passed": passed,
            "details": f"{usage.used // (1024**3)}GB used of {usage.total // (1024**3)}GB"
        }
    
    def check_memory(self):
        """Check memory usage"""
        mem = psutil.virtual_memory()
        percent = mem.percent
        passed = percent < 80
        
        return {
            "status": f"{'✅' if passed else '⚠️'} {percent:.1f}% used",
            "passed": passed,
            "details": f"{mem.used // (1024**3)}GB used of {mem.total // (1024**3)}GB"
        }
    
    def run_all_checks(self):
        """Run all security checks"""
        return {
            "Firewall Status": self.check_firewall(),
            "User Accounts": self.check_users(),
            "Disk Space": self.check_disk_space(),
            "Memory Usage": self.check_memory()
        }


class FileMonitor:
    """Simple file integrity monitor"""
    
    def __init__(self):
        self.watched_files = [
            '/etc/passwd',
            '/etc/group',
            '/etc/hosts'
        ]
    
    def get_file_hash(self, filepath):
        """Get SHA256 hash of file"""
        try:
            with open(filepath, 'rb') as f:
                return hashlib.sha256(f.read()).hexdigest()
        except:
            return None
    
    def scan_files(self):
        """Scan all watched files"""
        results = []
        for filepath in self.watched_files:
            file_hash = self.get_file_hash(filepath)
            if file_hash:
                results.append({
                    "file": filepath,
                    "hash": file_hash[:16] + "...",
                    "status": "✅ OK",
                    "size": os.path.getsize(filepath)
                })
            else:
                results.append({
                    "file": filepath,
                    "hash": "N/A",
                    "status": "❌ Error",
                    "size": 0
                })
        return results


class ProcessMonitor:
    """Simple process monitor"""
    
    def __init__(self):
        self.suspicious_names = ['nc', 'netcat', 'nmap', 'wireshark', 'tcpdump']
    
    def get_processes(self):
        """Get running processes"""
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                info = proc.info
                suspicious = any(s in info['name'].lower() for s in self.suspicious_names)
                processes.append({
                    'PID': info['pid'],
                    'Name': info['name'],
                    'CPU %': f"{info['cpu_percent']:.1f}",
                    'Memory %': f"{info['memory_percent']:.1f}",
                    'Status': '⚠️ Suspicious' if suspicious else '✅ Normal'
                })
            except:
                continue
        return sorted(processes, key=lambda x: float(x['CPU %']), reverse=True)[:20]


class IncidentScenarios:
    """Simple incident response scenarios"""
    
    def __init__(self):
        self.scenarios = {
            "Ransomware Attack": {
                "severity": "🔴 CRITICAL",
                "description": "Files being encrypted, ransom note detected",
                "steps": [
                    "1. Isolate affected systems from network",
                    "2. Identify patient zero",
                    "3. Check backups",
                    "4. Document everything",
                    "5. Contact authorities if needed"
                ]
            },
            "Data Breach": {
                "severity": "🔴 CRITICAL",
                "description": "Unauthorized data access detected",
                "steps": [
                    "1. Contain the breach",
                    "2. Assess what data was accessed",
                    "3. Preserve evidence",
                    "4. Notify affected parties",
                    "5. Review security controls"
                ]
            },
            "Phishing Attack": {
                "severity": "🟡 MEDIUM",
                "description": "User clicked malicious link",
                "steps": [
                    "1. Isolate user's machine",
                    "2. Reset compromised credentials",
                    "3. Scan for malware",
                    "4. Review email logs",
                    "5. User awareness training"
                ]
            },
            "DDoS Attack": {
                "severity": "🔴 CRITICAL",
                "description": "Service unavailable due to traffic flood",
                "steps": [
                    "1. Enable DDoS mitigation",
                    "2. Contact ISP/CDN provider",
                    "3. Block malicious IPs",
                    "4. Monitor traffic patterns",
                    "5. Scale resources if needed"
                ]
            }
        }
    
    def get_all_scenarios(self):
        """Get all scenarios"""
        return self.scenarios
