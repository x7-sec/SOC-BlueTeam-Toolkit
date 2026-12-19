# 🛡️ SOC Blue Team Analyst Toolkit

An all-in-one Python security operations toolkit designed for **SOC Tier 1 / Tier 2 Analysts** to streamline daily incident triage, digital forensics, and response workflows. Built using only Python's standard library with zero external dependencies.

## 🚀 Included Modules

1. **📧 Email Phishing Forensics (`phishing_detector.py`)**
   * Parses raw `.eml` files to detect sender spoofing (`From` vs `Return-Path`), verifies `SPF/DKIM/DMARC` authentication results, and extracts suspicious URLs.
2. **🪟 Windows Event Log Hunter (`win_hunter.py`)**
   * Hunts through Windows Security Event Logs for Active Directory attack chains, including Brute-Force logins (`Event ID 4625/4624`), obfuscated PowerShell execution (`Event ID 4688`), and unauthorized backdoor account creation (`Event ID 4720`).
3. **🧬 Static Malware Scanner (`malware_scanner.py`)**
   * Safely inspects suspicious binaries without execution by calculating `MD5` and `SHA256` hashes, extracting embedded C2 URLs/IPs, and flagging persistence indicators.
4. **🚨 Automated Incident Response Playbook (`ir_playbook.py`)**
   * Executes NIST-aligned containment steps (EDR host isolation, AD account disablement, Firewall/DNS IOC blocking) and automatically generates a structured Markdown `INCIDENT_REPORT.md`.
5. **🐧 Linux Privilege Escalation Hunter (`linux_hunter.py`)**
   * Detects Linux server privilege escalation attempts in authentication logs, including SUID binary enumeration (`T1548.001`), sudo shell abuse (`T1548.003`), suspicious root cron jobs (`T1053.003`), and unauthorized admin group changes (`T1098`). 

## 🛠️ Tech Stack
* **Language:** Python 3 (Standard Library: `email`, `hashlib`, `re`, `collections`, `datetime`)
* **Frameworks:** MITRE ATT&CK, NIST Incident Response Lifecycle

## ⚙️ How to Run
Launch the interactive SOC Toolkit menu:
```bash
python3 toolkit.py
```
