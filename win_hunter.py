from collections import Counter

def hunt_windows_logs(log_file):
    print(f"\n🔍 [WINDOWS FORENSICS] Scanning '{log_file}' for Active Directory & Host attacks...\n")
    failed_attempts = Counter()

    with open(log_file, "r") as f:
        for line in f:
            line = line.strip()
            if "EventID=4625" in line:
                user = line.split("User=")[1].split(" ")[0]
                failed_attempts[user] += 1

            elif "EventID=4624" in line:
                user = line.split("User=")[1].split(" ")[0]
                if failed_attempts[user] >= 3:
                    print(f"🚨 [ALERT - T1110] Brute-Force Success! User '{user}' logged in after {failed_attempts[user]} failed attempts.")
                    print(f"   └── Log: {line}\n")

            elif "EventID=4688" in line and ("powershell" in line.lower() and "-enc" in line.lower()):
                print(f"🚨 [ALERT - T1059.001] Obfuscated PowerShell Execution Detected!")
                print(f"   └── Log: {line}\n")

            elif "EventID=4720" in line:
                target = line.split("TargetUser=")[1].split(" ")[0]
                print(f"🚨 [ALERT - T1136] Unauthorized Backdoor Account Created: '{target}'")
                print(f"   └── Log: {line}\n")

if __name__ == "__main__":
    hunt_windows_logs("win_events.log")
