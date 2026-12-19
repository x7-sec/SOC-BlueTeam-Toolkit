import re
from email import policy
from email.parser import BytesParser

def analyze_eml(file_path):
    with open(file_path, "rb") as f:
        msg = BytesParser(policy=policy.default).parse(f)

    sender = msg.get("From", "")
    return_path = msg.get("Return-Path", "")
    auth_results = msg.get("Authentication-Results", "")
    subject = msg.get("Subject", "")
    body = msg.get_body(preferencelist=('plain')).get_content()

    print(f"\n📧 [EMAIL FORENSICS REPORT] File: {file_path}")
    print(f"   Subject     : {subject}")
    print(f"   Visible From: {sender}")
    print(f"   Return-Path : {return_path}")

    risk_score = 0
    reasons = []

    # 1. Sender Spoofing (From менен Return-Path дал келбесе)
    from_domain = sender.split("@")[-1].replace(">", "").strip()
    ret_domain = return_path.split("@")[-1].replace(">", "").strip()
    if from_domain != ret_domain:
        risk_score += 40
        reasons.append(f"Email Spoofing Detected: '{from_domain}' != '{ret_domain}'")

    # 2. SPF / DKIM / DMARC текшерүү
    if "spf=fail" in auth_results.lower() or "dmarc=fail" in auth_results.lower():
        risk_score += 40
        reasons.append("Authentication Failed (SPF/DMARC check failed)")

    # 3. Шектүү шилтемелерди издөө
    urls = re.findall(r'https?://[^\s<>"]+', body)
    for url in urls:
        if "http://" in url or not url.startswith("https://mbank.kg"):
            risk_score += 20
            reasons.append(f"Suspicious URL Found: {url}")

    print(f"   Risk Score  : {risk_score}/100")
    if risk_score >= 50:
        print("   🚨 VERDICT  : PHISHING ATTACK! Quarantine email & block sender IP.")
        for r in reasons:
            print(f"      └── {r}")
    else:
        print("   ✅ VERDICT  : LEGITIMATE EMAIL.")

if __name__ == "__main__":
    analyze_eml("sample_phishing.eml")
