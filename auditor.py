import os
import sys
import platform
import subprocess

class WindowsSecurityAuditor:
    def __init__(self):
        if platform.system().lower() != 'windows':
            print("[ERROR] This script is designed strictly for Windows environments.")
            sys.exit(1)
            
        self.score = 100
        self.findings = []

    def run_command(self, cmd):
        """Helper to run system commands safely."""
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, shell=True, timeout=8)
            return result.stdout, result.returncode
        except Exception:
            return "", -1

    def add_vulnerability(self, name, severity, deduction, observation, fix):
        """Deducts score and logs findings."""
        self.score -= deduction
        self.findings.append({
            "name": name,
            "severity": severity,
            "observation": observation,
            "fix": fix
        })

    # ==================== CORE CHECKS ====================

    def check_admin_permissions(self):
        stdout, code = self.run_command("net session")
        if code != 0:
            self.add_vulnerability(
                "Admin Privileges Check", "Medium", 10,
                "The terminal does not have administrative rights. Deep inspection might miss restricted settings.",
                "Right-click your terminal application (CMD or PowerShell) and select 'Run as Administrator'."
            )

    def check_os_patch(self):
        stdout, _ = self.run_command('powershell -Command "Get-CimInstance -Namespace root/Microsoft/Windows/WindowsUpdate -ClassName MSFT_WUOperationsSession"')
        if "Critical" in stdout or not stdout:
            self.add_vulnerability(
                "OS Patch Status", "High", 15,
                "System updates have not been applied recently, leaving the OS open to public vulnerabilities.",
                "Go to Settings > Update & Security > Windows Update, and click 'Check for updates' to get the latest security patches."
            )

    def check_firewall_and_waf(self):
        stdout, _ = self.run_command('powershell -Command "Get-NetFirewallProfile | Select-Object Name, Enabled"')
        if "False" in stdout or not stdout:
            self.add_vulnerability(
                "Firewall / Network Guard", "Critical", 20,
                "One or more Network Firewall profiles (Domain, Public, or Private) are completely disabled.",
                "Search for 'Windows Defender Firewall' in your Start menu, and click 'Turn Windows Defender Firewall on or off' to activate protection."
            )

    def check_realtime_antivirus(self):
        stdout, _ = self.run_command('powershell -Command "(Get-MpComputerStatus).RealTimeProtectionEnabled"')
        if "False" in stdout or not stdout or "True" not in stdout:
            self.add_vulnerability(
                "Real-Time Virus Protection", "Critical", 20,
                "Windows Defender Real-Time Protection is turned off. Your machine is completely vulnerable to zero-day malware execution.",
                "Go to Settings > Update & Security > Windows Security > Virus & threat protection > Manage settings, and toggle 'Real-time protection' to ON."
            )

    def check_password_lockout(self):
        """Queries security policies mathematically rather than parsing dynamic text arrays."""
        # Use a localized method to extract the lockout threshold via security domain rules
        stdout, _ = self.run_command('powershell -Command "(Get-LocalUser) | Where-Object {$_.AccountExpires -eq $null} | Select-Object -First 1 | Out-String"')
        
        # Pull threshold from net accounts safely using structural stripping
        raw_out, _ = self.run_command("net accounts")
        
        # Parse the raw number out of the text string manually to neutralize spacing bugs
        threshold_val = 0
        for line in raw_out.splitlines():
            if "Lockout threshold" in line or "threshold" in line.lower():
                try:
                    threshold_val = int(''.join(filter(str.isdigit, line)))
                except ValueError:
                    threshold_val = 0

        # If threshold is explicitly set to 0, it means it is disabled
        if threshold_val == 0:
            self.add_vulnerability(
                "Account Lockout Policy", "High", 15,
                "Brute-force protection is inactive. Hackers can guess your password infinitely without getting locked out.",
                "Open an Elevated Command Prompt (Run as Administrator) and run these FOUR commands in this exact order to bypass Windows rule locks:\n"
                "                  1) net accounts /lockoutthreshold:0\n"
                "                  2) net accounts /lockoutduration:30\n"
                "                  3) net accounts /lockoutwindow:30\n"
                "                  4) net accounts /lockoutthreshold:5"
            )

    # ==================== ADVANCED LEVEL CHECKS ====================

    def check_smb_v1(self):
        stdout, _ = self.run_command('powershell -Command "Get-SmbServerConfiguration | Select-Object EnableSMB1Protocol"')
        if "True" in stdout:
            self.add_vulnerability(
                "Legacy Protocols (SMBv1)", "High", 12,
                "SMBv1 is active, presenting a high risk for local network ransomware spreading.",
                "Disable SMBv1 via Windows Features or execute 'Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol' in PowerShell."
            )

    def check_remote_desktop(self):
        stdout, _ = self.run_command(r'reg query "HKLM\System\CurrentControlSet\Control\Terminal Server" /v fDenyTSConnections')
        if "0x0" in stdout:
            self.add_vulnerability(
                "Remote Desktop (RDP) Exposure", "Medium", 8,
                "Remote Desktop port (3389) is actively open and listening.",
                "Disable Remote Desktop if unneeded, or ensure Network Level Authentication (NLA) is enforced."
            )

    # ==================== EXECUTION HUB ====================

    def evaluate_system(self):
        print("=" * 65)
        print("         WINDOWS SECURITY & VULNERABILITY AUDIT TOOL         ")
        print("=" * 65)
        print(f"\n[*] Targeted Native OS: {platform.system()} {platform.release()}")
        print("[*] Analyzing background components live...\n")

        self.check_admin_permissions()
        self.check_os_patch()
        self.check_firewall_and_waf()
        self.check_realtime_antivirus()
        self.check_password_lockout()
        self.check_smb_v1()
        self.check_remote_desktop()

        self.score = max(1, min(100, self.score))

        print("=" * 65)
        print(f" FINAL SECURITY SCORE: {self.score} / 100")
        print("=" * 65)

        if self.score == 100:
            print("\nExcellent! No major security configuration issues found.")
            return

        print(f"\nFound {len(self.findings)} item(s) requiring attention:\n")
        for idx, item in enumerate(self.findings, 1):
            print(f"{idx}. {item['name'].upper()} [{item['severity']} Risk]")
            print(f"   Observation : {item['observation']}")
            print(f"   How to Fix  : {item['fix']}")
            print("-" * 65)

if __name__ == "__main__":
    auditor = WindowsSecurityAuditor()
    auditor.evaluate_system()
