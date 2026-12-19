import os

def main_menu():
    while True:
        print("\n" + "="*55)
        print("🛡️  SOC BLUE TEAM ANALYST TOOLKIT (ALL-IN-ONE)")
        print("="*55)
        print("1. 📧 Email Phishing Forensics (Analyze .eml headers)")
        print("2. 🪟 Windows Event Log Hunter (AD & Brute-Force)")
        print("3. 🧬 Static Malware Scanner (MD5/SHA256 & Strings)")
        print("4. 🚨 Automated Incident Response Playbook & Report")
        print("5. 🐧 Linux Privilege Escalation Hunter (Root Attacks)")
        print("0. Exit")
        print("="*55)
        
        choice = input("Select a tool to run (0-5): ").strip()
        
        if choice == "1":
            os.system("python3 phishing_detector.py")
        elif choice == "2":
            os.system("python3 win_hunter.py")
        elif choice == "3":
            os.system("python3 malware_scanner.py")
        elif choice == "4":
            os.system("python3 ir_playbook.py")
        elif choice == "5":
            os.system("python3 linux_hunter.py")
        elif choice == "0":
            print("Exiting SOC Toolkit. Stay safe!")
            break
        else:
            print("[!] Invalid choice. Please enter 0-5.")

if __name__ == "__main__":
    main_menu()
