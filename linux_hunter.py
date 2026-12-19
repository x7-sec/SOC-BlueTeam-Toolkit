import re

def hunt_linux_privesc(log_file):
    print(f"\n🐧 [LINUX SECURITY FORENSICS] Scanning '{log_file}' for Privilege Escalation...\n")
    
    with open(log_file, "r") as f:
        for line in f:
            line = line.strip()
            
            # 1. Detect SUID binary enumeration (MITRE ATT&CK T1548.001)
            if "find" in line and "-perm" in line and ("4000" in line or "u=s" in line):
                print("🚨 [ALERT - T1548.001] SUID Binary Enumeration Detected!")
                print(f"   └── Attacker is hunting for misconfigured root binaries.")
                print(f"   └── Log: {line}\n")
                
            # 2. Detect Sudo abuse to spawn an interactive root shell (MITRE ATT&CK T1548.003)
            elif "sudo" in line and "USER=root" in line and any(shell in line for shell in ["/bin/bash", "/bin/sh", "python3", "vim"]):
                print("🚨 [CRITICAL - T1548.003] Sudo Privilege Escalation to ROOT!")
                print(f"   └── Attacker spawned an interactive root shell via sudo.")
                print(f"   └── Log: {line}\n")
                
            # 3. Detect suspicious root Cron Job execution from temporary directories (MITRE ATT&CK T1053.003)
            elif "CRON" in line and ("/tmp/" in line or "/dev/shm/" in line):
                print("🚨 [ALERT - T1053.003] Suspicious Root Cron Job Execution!")
                print(f"   └── Malware executing from temporary directory as root.")
                print(f"   └── Log: {line}\n")
                
            # 4. Detect unauthorized addition to privileged sudo/admin group (MITRE ATT&CK T1098)
            elif "usermod" in line and ("sudo" in line or "wheel" in line or "root" in line):
                print("🚨 [CRITICAL - T1098] Unauthorized Admin Group Modification!")
                print(f"   └── Attacker added a service account to privileged sudo group.")
                print(f"   └── Log: {line}\n")

if __name__ == "__main__":
    hunt_linux_privesc("linux_auth.log")
