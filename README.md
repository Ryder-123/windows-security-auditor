# windows-security-auditor
A Python-based Windows Security Audit Tool that evaluates system security configurations, identifies potential vulnerabilities, and generates a security score with recommended remediation steps
# Windows Security & Vulnerability Audit Tool

A Python-based Windows Security Auditing Tool that evaluates essential system security configurations, identifies potential security weaknesses, and calculates a security score based on predefined risk levels.

## Overview

The Windows Security & Vulnerability Audit Tool is a Python-based cybersecurity project designed to assess important security configurations of a Windows operating system.

The tool performs seven security checks using native Windows commands and PowerShell to identify potentially insecure configurations. Each detected issue is assigned a severity level and a predefined score deduction.

Based on the findings, the tool calculates an overall security score out of 100 and provides observations along with recommended remediation steps to help users improve their system security.

## Objectives

- Evaluate important Windows security configurations.
- Identify potential security weaknesses in the operating system.
- Assess security risks using predefined severity levels.
- Calculate an overall system security score.
- Provide recommendations for resolving detected security issues.
- Demonstrate the practical application of Python in cybersecurity and system auditing.

## Features

- **Administrator Privilege Check:** Determines whether the terminal is running with administrative privileges.
- **Operating System Patch Check:** Inspects Windows Update-related information.
- **Firewall Security Check:** Examines the enabled status of Windows Firewall profiles.
- **Real-Time Antivirus Check:** Checks the real-time protection status of Microsoft Defender.
- **Account Lockout Policy Check:** Examines the account lockout threshold configuration.
- **SMBv1 Protocol Check:** Identifies whether the legacy SMBv1 protocol is enabled.
- **Remote Desktop Check:** Examines the Windows Remote Desktop configuration.
- **Security Scoring System:** Calculates a score out of 100 based on detected issues.
- **Remediation Recommendations:** Provides suggested actions to address identified weaknesses.

## Security Checks and Scoring

The tool uses a deduction-based scoring mechanism. Each detected security issue reduces the initial score of 100 according to its predefined severity.

| Security Check | Severity | Deduction |
|---|---|---:|
| Administrator Privileges | Medium | 10 |
| OS Patch Status | High | 15 |
| Firewall Status | Critical | 20 |
| Real-Time Antivirus | Critical | 20 |
| Account Lockout Policy | High | 15 |
| SMBv1 Protocol | High | 12 |
| Remote Desktop Exposure | Medium | 8 |

**Scoring Formula:**

Final Score = Maximum of 1 and Minimum of 100 and (100 − Total Deductions).

The final score is restricted to a range of 1–100.

## Technologies Used

- **Programming Language:** Python
- **Operating System:** Microsoft Windows
- **PowerShell:** Used for querying Windows security configurations.
- **Windows Command-Line Utilities:** Used for system-level inspection.
- **Python Libraries:** os, sys, platform, subprocess.

## System Requirements

- Windows 10 or Windows 11.
- Python 3 installed.
- Command Prompt or PowerShell.
- Administrator privileges recommended for more comprehensive inspection.

## Installation

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd windows-security-auditor
```

**3. Run the Python script**

```bash
python auditor.py
```

For better inspection coverage, open Command Prompt or PowerShell as Administrator before executing the script.

## How It Works

1. The program verifies that the execution environment is Windows.
2. It initializes the security score to 100.
3. It performs seven predefined security checks.
4. Each detected issue is recorded with its severity, observation and suggested fix.
5. Relevant deductions are applied to the initial security score.
6. The final score and identified security findings are displayed in the terminal.

## Sample Output

The program displays:

- Target Windows operating system and version.
- Final security score out of 100.
- Number of detected security issues.
- Name and severity of each finding.
- Observation describing the identified issue.
- Recommended remediation steps.

## Limitations

- The tool is currently designed exclusively for Windows operating systems.
- The assessment is limited to seven predefined security checks.
- Some checks may require administrative privileges.
- The tool relies on native Windows commands and PowerShell queries.
- The OS patch check uses a limited query and does not provide a comprehensive assessment of installed security updates.
- The results represent a basic configuration audit and should not be considered a complete professional vulnerability assessment.

## Future Scope

- Introduce a graphical user interface (GUI).
- Generate downloadable security audit reports in PDF format.
- Expand the number of Windows security checks.
- Improve detection accuracy and error handling.
- Add historical security score tracking.
- Introduce automated security configuration recommendations.
- Implement detailed risk analysis and reporting.

## Disclaimer

This project is developed for educational and cybersecurity learning purposes. It is intended to help users understand basic Windows security configurations and identify potential security weaknesses.

The results should not be treated as a guarantee of system security or a replacement for professional security auditing.

## Author

**Richik Bhattacharya**

BCA Student | Institute of Engineering & Management, Kolkata


---

If you find this project useful, consider giving the repository a star!
