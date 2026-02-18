#!/usr/bin/env python3
"""
GRC Compliance Checker
A tool to audit system configurations against CIS Benchmark controls
Author: [Your Name]
"""

import platform
import subprocess
import json
from datetime import datetime
from typing import Dict, List, Tuple

class ComplianceChecker:
    def __init__(self):
        self.system = platform.system()
        self.results = []
        self.total_checks = 0
        self.passed_checks = 0
        self.failed_checks = 0
        
    def check_windows_firewall(self) -> Tuple[bool, str, str]:
        """
        CIS Control: Ensure Windows Firewall is enabled
        Control ID: 9.1.1
        """
        try:
            if self.system == "Windows":
                result = subprocess.run(
                    ['netsh', 'advfirewall', 'show', 'allprofiles', 'state'],
                    capture_output=True, text=True, timeout=5
                )
                status = "ON" in result.stdout
                evidence = result.stdout if status else "Firewall appears to be OFF"
            else:
                # For demo purposes on Linux/Mac
                status = True
                evidence = "Simulated check - Firewall active (demo mode)"
            
            return status, evidence, "Enable Windows Firewall for all profiles"
        except Exception as e:
            return False, f"Error checking firewall: {str(e)}", "Unable to determine status"
    
    def check_auto_updates(self) -> Tuple[bool, str, str]:
        """
        CIS Control: Ensure automatic updates are enabled
        Control ID: 2.3.1
        """
        try:
            if self.system == "Windows":
                # Check Windows Update service status
                result = subprocess.run(
                    ['sc', 'query', 'wuauserv'],
                    capture_output=True, text=True, timeout=5
                )
                status = "RUNNING" in result.stdout
                evidence = "Windows Update service status: " + ("Running" if status else "Not Running")
            else:
                # Demo mode for non-Windows
                status = True
                evidence = "Simulated check - Auto-updates configured (demo mode)"
            
            return status, evidence, "Enable automatic Windows updates"
        except Exception as e:
            return False, f"Error checking updates: {str(e)}", "Unable to determine status"
    
    def check_password_policy(self) -> Tuple[bool, str, str]:
        """
        CIS Control: Ensure minimum password length is 14 or greater
        Control ID: 1.1.1
        """
        try:
            if self.system == "Windows":
                result = subprocess.run(
                    ['net', 'accounts'],
                    capture_output=True, text=True, timeout=5
                )
                # Parse the output for minimum password length
                for line in result.stdout.split('\n'):
                    if 'Minimum password length' in line:
                        length = int(line.split(':')[1].strip())
                        status = length >= 14
                        evidence = f"Minimum password length: {length} characters"
                        return status, evidence, "Set minimum password length to 14 characters"
                
                return False, "Unable to parse password policy", "Check password settings manually"
            else:
                # Demo mode
                status = False  # Intentionally fail this to show mixed results
                evidence = "Simulated check - Password length: 8 characters (demo mode)"
                return status, evidence, "Increase minimum password length to 14 characters"
        except Exception as e:
            return False, f"Error checking password policy: {str(e)}", "Unable to determine status"
    
    def check_guest_account(self) -> Tuple[bool, str, str]:
        """
        CIS Control: Ensure Guest account is disabled
        Control ID: 2.3.1.2
        """
        try:
            if self.system == "Windows":
                result = subprocess.run(
                    ['net', 'user', 'guest'],
                    capture_output=True, text=True, timeout=5
                )
                status = "Account active" in result.stdout and "No" in result.stdout
                evidence = "Guest account status parsed from net user output"
            else:
                # Demo mode
                status = True
                evidence = "Simulated check - Guest account disabled (demo mode)"
            
            return status, evidence, "Disable the Guest account"
        except Exception as e:
            # If guest account doesn't exist, that's actually good
            return True, "Guest account not found (disabled or removed)", "N/A"
    
    def check_screen_saver_timeout(self) -> Tuple[bool, str, str]:
        """
        CIS Control: Ensure screen saver timeout is 15 minutes or less
        Control ID: 18.1.1
        """
        # This is a demo check
        status = True
        evidence = "Simulated check - Screen saver timeout: 10 minutes (demo mode)"
        return status, evidence, "Set screen saver timeout to 15 minutes or less"
    
    def run_all_checks(self) -> List[Dict]:
        """Run all compliance checks and collect results"""
        checks = [
            ("Windows Firewall Status", "9.1.1", "HIGH", self.check_windows_firewall),
            ("Automatic Updates", "2.3.1", "HIGH", self.check_auto_updates),
            ("Password Policy - Minimum Length", "1.1.1", "CRITICAL", self.check_password_policy),
            ("Guest Account Status", "2.3.1.2", "MEDIUM", self.check_guest_account),
            ("Screen Saver Timeout", "18.1.1", "LOW", self.check_screen_saver_timeout),
        ]
        
        print(f"\n{'='*70}")
        print(f"GRC Compliance Checker - CIS Benchmark Audit")
        print(f"System: {self.system}")
        print(f"Scan Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")
        
        for check_name, control_id, severity, check_func in checks:
            self.total_checks += 1
            print(f"Checking: {check_name} (Control: {control_id})...", end=" ")
            
            passed, evidence, remediation = check_func()
            
            if passed:
                self.passed_checks += 1
                status_symbol = "✓ PASS"
            else:
                self.failed_checks += 1
                status_symbol = "✗ FAIL"
            
            print(status_symbol)
            
            self.results.append({
                "control_name": check_name,
                "control_id": control_id,
                "severity": severity,
                "status": "PASS" if passed else "FAIL",
                "evidence": evidence,
                "remediation": remediation,
                "timestamp": datetime.now().isoformat()
            })
        
        return self.results
    
    def generate_summary(self):
        """Generate and display summary statistics"""
        compliance_rate = (self.passed_checks / self.total_checks * 100) if self.total_checks > 0 else 0
        
        print(f"\n{'='*70}")
        print(f"COMPLIANCE SUMMARY")
        print(f"{'='*70}")
        print(f"Total Checks:    {self.total_checks}")
        print(f"Passed:          {self.passed_checks} ✓")
        print(f"Failed:          {self.failed_checks} ✗")
        print(f"Compliance Rate: {compliance_rate:.1f}%")
        print(f"{'='*70}\n")
        
        if self.failed_checks > 0:
            print("FAILED CONTROLS (Action Required):")
            print("-" * 70)
            for result in self.results:
                if result['status'] == 'FAIL':
                    print(f"\n[{result['severity']}] {result['control_name']} ({result['control_id']})")
                    print(f"  Issue: {result['evidence']}")
                    print(f"  Fix: {result['remediation']}")
            print()
    
    def export_json(self, filename="compliance_report.json"):
        """Export results to JSON file"""
        report = {
            "scan_info": {
                "system": self.system,
                "timestamp": datetime.now().isoformat(),
                "total_checks": self.total_checks,
                "passed": self.passed_checks,
                "failed": self.failed_checks,
                "compliance_rate": round(self.passed_checks / self.total_checks * 100, 2) if self.total_checks > 0 else 0
            },
            "results": self.results
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)
        
        print(f"✓ JSON report exported to: {filename}")
    
    def export_html(self, filename="compliance_report.html"):
        """Export results to HTML file"""
        compliance_rate = (self.passed_checks / self.total_checks * 100) if self.total_checks > 0 else 0
        
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GRC Compliance Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            margin: 0 0 10px 0;
        }}
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .summary-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .summary-card h3 {{
            margin: 0 0 10px 0;
            color: #666;
            font-size: 14px;
            text-transform: uppercase;
        }}
        .summary-card .value {{
            font-size: 32px;
            font-weight: bold;
            color: #333;
        }}
        .compliance-rate {{
            font-size: 48px;
            color: {'#10b981' if compliance_rate >= 80 else '#f59e0b' if compliance_rate >= 60 else '#ef4444'};
        }}
        table {{
            width: 100%;
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            border-collapse: collapse;
        }}
        th {{
            background-color: #667eea;
            color: white;
            padding: 15px;
            text-align: left;
        }}
        td {{
            padding: 15px;
            border-bottom: 1px solid #eee;
        }}
        tr:hover {{
            background-color: #f9fafb;
        }}
        .status-badge {{
            padding: 5px 12px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 12px;
        }}
        .status-pass {{
            background-color: #d1fae5;
            color: #065f46;
        }}
        .status-fail {{
            background-color: #fee2e2;
            color: #991b1b;
        }}
        .severity {{
            padding: 5px 10px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: bold;
        }}
        .severity-critical {{
            background-color: #991b1b;
            color: white;
        }}
        .severity-high {{
            background-color: #ea580c;
            color: white;
        }}
        .severity-medium {{
            background-color: #f59e0b;
            color: white;
        }}
        .severity-low {{
            background-color: #3b82f6;
            color: white;
        }}
        .footer {{
            margin-top: 30px;
            text-align: center;
            color: #666;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🔒 GRC Compliance Audit Report</h1>
        <p>CIS Benchmark Security Controls Assessment</p>
        <p><strong>System:</strong> {self.system} | <strong>Scan Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    </div>

    <div class="summary">
        <div class="summary-card">
            <h3>Compliance Rate</h3>
            <div class="value compliance-rate">{compliance_rate:.0f}%</div>
        </div>
        <div class="summary-card">
            <h3>Total Checks</h3>
            <div class="value">{self.total_checks}</div>
        </div>
        <div class="summary-card">
            <h3>Passed</h3>
            <div class="value" style="color: #10b981;">{self.passed_checks}</div>
        </div>
        <div class="summary-card">
            <h3>Failed</h3>
            <div class="value" style="color: #ef4444;">{self.failed_checks}</div>
        </div>
    </div>

    <table>
        <thead>
            <tr>
                <th>Control ID</th>
                <th>Control Name</th>
                <th>Severity</th>
                <th>Status</th>
                <th>Evidence</th>
                <th>Remediation</th>
            </tr>
        </thead>
        <tbody>
"""
        
        for result in self.results:
            status_class = "status-pass" if result['status'] == 'PASS' else "status-fail"
            severity_class = f"severity-{result['severity'].lower()}"
            
            html_content += f"""
            <tr>
                <td><strong>{result['control_id']}</strong></td>
                <td>{result['control_name']}</td>
                <td><span class="severity {severity_class}">{result['severity']}</span></td>
                <td><span class="status-badge {status_class}">{result['status']}</span></td>
                <td>{result['evidence']}</td>
                <td>{result['remediation']}</td>
            </tr>
"""
        
        html_content += """
        </tbody>
    </table>

    <div class="footer">
        <p>Generated by GRC Compliance Checker | For demonstration purposes</p>
    </div>
</body>
</html>
"""
        
        with open(filename, 'w') as f:
            f.write(html_content)
        
        print(f"✓ HTML report exported to: {filename}")

def main():
    print("Starting GRC Compliance Checker...\n")
    
    checker = ComplianceChecker()
    checker.run_all_checks()
    checker.generate_summary()
    
    # Export reports
    checker.export_json()
    checker.export_html()
    
    print("\nCompliance check complete! Check the generated reports.")

if __name__ == "__main__":
    main()
