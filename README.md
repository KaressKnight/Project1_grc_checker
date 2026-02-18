# 🔒 GRC Compliance Checker

A Python-based automated compliance auditing tool that checks system configurations against CIS (Center for Internet Security) Benchmark controls and generates detailed compliance reports.

## 📋 Project Overview

This tool automates security compliance checks for system configurations, helping organizations maintain adherence to industry-standard security frameworks. It's designed to demonstrate practical GRC (Governance, Risk, and Compliance) skills including risk assessment, policy compliance, and security auditing.

## ✨ Features

- **Automated Compliance Checks**: Runs multiple CIS Benchmark control checks automatically
- **Risk-Based Prioritization**: Controls are categorized by severity (CRITICAL, HIGH, MEDIUM, LOW)
- **Multiple Report Formats**: 
  - Terminal output with real-time status
  - JSON export for integration with other tools
  - Professional HTML report with visual dashboard
- **Evidence Collection**: Captures technical evidence for each control check
- **Remediation Guidance**: Provides clear steps to fix failed controls

## 🎯 CIS Controls Implemented

| Control ID | Control Name | Severity | Description |
|------------|-------------|----------|-------------|
| 9.1.1 | Windows Firewall Status | HIGH | Ensures firewall is enabled for all profiles |
| 2.3.1 | Automatic Updates | HIGH | Verifies auto-updates are configured |
| 1.1.1 | Password Policy - Min Length | CRITICAL | Checks minimum password length ≥ 14 characters |
| 2.3.1.2 | Guest Account Status | MEDIUM | Ensures Guest account is disabled |
| 18.1.1 | Screen Saver Timeout | LOW | Verifies screen lock timeout ≤ 15 minutes |

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher
- Windows, Linux, or macOS (Windows for full functionality)
- Administrator/root privileges for some checks

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/grc-compliance-checker.git
cd grc-compliance-checker
```

2. No external dependencies required! Uses only Python standard library.

### Usage

Run the compliance checker:

```bash
python compliance_checker.py
```

**On Windows (for full functionality):**
```bash
# Run as Administrator for complete system checks
python compliance_checker.py
```

**On Linux/macOS:**
```bash
# Runs in demo mode with simulated checks
python3 compliance_checker.py
```

### Output Files

After running, you'll get:
- `compliance_report.json` - Machine-readable results for automation
- `compliance_report.html` - Professional visual report (open in browser)

## 📊 Sample Output

```
======================================================================
GRC Compliance Checker - CIS Benchmark Audit
System: Windows
Scan Date: 2024-02-16 10:30:45
======================================================================

Checking: Windows Firewall Status (Control: 9.1.1)... ✓ PASS
Checking: Automatic Updates (Control: 2.3.1)... ✓ PASS
Checking: Password Policy - Minimum Length (Control: 1.1.1)... ✗ FAIL
Checking: Guest Account Status (Control: 2.3.1.2)... ✓ PASS
Checking: Screen Saver Timeout (Control: 18.1.1)... ✓ PASS

======================================================================
COMPLIANCE SUMMARY
======================================================================
Total Checks:    5
Passed:          4 ✓
Failed:          1 ✗
Compliance Rate: 80.0%
======================================================================
```

## 🛠️ Technical Implementation

### Architecture

- **Object-Oriented Design**: `ComplianceChecker` class manages all audit operations
- **Modular Check Functions**: Each control has its own method for easy expansion
- **Cross-Platform Support**: Gracefully handles different operating systems
- **Error Handling**: Robust exception handling for system commands
- **Reporting Engine**: Multi-format output generation (terminal, JSON, HTML)

### Technologies Used

- **Python 3**: Core programming language
- **subprocess**: System command execution
- **json**: Structured data export
- **platform**: OS detection
- **datetime**: Timestamp generation

## 📈 Future Enhancements

- [ ] Add more CIS Benchmark controls (expand to 20+ checks)
- [ ] Support for NIST 800-53 framework
- [ ] PDF report generation
- [ ] Email notification for failed controls
- [ ] Database integration for historical tracking
- [ ] Web dashboard interface
- [ ] API endpoint for CI/CD integration
- [ ] Scheduled automated scans

## 🎓 Learning Objectives

This project demonstrates:
- Understanding of security compliance frameworks (CIS Benchmarks)
- Automation of GRC processes
- Risk assessment and prioritization
- Technical audit evidence collection
- Professional report generation
- Python scripting for security operations
- Cross-platform development considerations

## 📝 Use Cases

- **IT Security Teams**: Regular compliance auditing
- **GRC Professionals**: Evidence collection for audits
- **System Administrators**: Security configuration validation
- **Compliance Auditors**: Automated control testing
- **DevSecOps**: Integration into CI/CD pipelines

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional CIS controls
- Support for other compliance frameworks
- Enhanced reporting features
- Performance optimizations

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**[Your Name]**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- Portfolio: [Your Portfolio](https://yourportfolio.com)

## 🙏 Acknowledgments

- CIS (Center for Internet Security) for their benchmark frameworks
- The open-source security community

---

**Note**: This tool is for educational and demonstration purposes. Always consult with your organization's security team before implementing automated compliance tools in production environments.
