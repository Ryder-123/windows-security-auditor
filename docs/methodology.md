# Project Methodology

## 1. System Initialization

The application begins by checking the operating system using Python's platform module.

If the operating system is not Windows, the application displays an error message and terminates execution.

The initial security score is set to 100.

## 2. System Command Execution

The application uses Python's subprocess module to execute native Windows commands and PowerShell queries.

A helper function captures command output and return codes. A timeout is also specified to prevent commands from running indefinitely.

## 3. Security Assessment

The application performs seven predefined security checks.

### 3.1 Administrator Privileges

Uses the `net session` command to determine whether the current terminal has administrative privileges.

If administrative access is unavailable, a Medium-severity finding is recorded.

### 3.2 Operating System Patch Status

Uses a PowerShell query to inspect Windows Update-related information.

The current implementation flags the condition when the query returns no output or contains the word "Critical".

### 3.3 Firewall Status

Uses `Get-NetFirewallProfile` to examine the enabled status of Windows Firewall profiles.

If a disabled profile is detected or the command returns no output, a Critical-severity finding is recorded.

### 3.4 Real-Time Antivirus Protection

Uses the Microsoft Defender PowerShell command `Get-MpComputerStatus` to inspect real-time protection.

If real-time protection is disabled or the expected status cannot be obtained, a Critical-severity finding is recorded.

### 3.5 Account Lockout Policy

Uses the `net accounts` command to retrieve account policy information.

The application extracts the lockout threshold and identifies a threshold of zero as a potential security weakness.

### 3.6 SMBv1 Protocol

Uses `Get-SmbServerConfiguration` to inspect the SMBv1 protocol configuration.

If SMBv1 is enabled, a High-severity finding is recorded.

### 3.7 Remote Desktop Configuration

Uses a Windows Registry query to inspect the Remote Desktop connection setting.

If the registry value indicates that Remote Desktop connections are enabled, a Medium-severity finding is recorded.

## 4. Risk Classification

Each finding is assigned a predefined severity level:

- Critical: High-priority security concern.
- High: Significant security concern.
- Medium: Configuration that requires attention.

## 5. Security Scoring Mechanism

The application starts with a score of 100.

Each detected issue reduces the score according to its predefined deduction.

| Severity | Deduction depends on check |
|---|---|
| Critical | 20 points |
| High | 12 or 15 points |
| Medium | 8 or 10 points |

The score is restricted to a minimum of 1 and a maximum of 100.

## 6. Reporting

After completing all security checks, the application displays:

- Final security score.
- Total number of identified findings.
- Name of each security issue.
- Severity classification.
- Observation describing the issue.
- Recommended remediation action.

## 7. Conclusion

The methodology combines Python programming, Windows command-line utilities and PowerShell to perform basic automated security configuration auditing.

The deduction-based scoring mechanism provides a simplified way to understand the security status of the examined configurations.
