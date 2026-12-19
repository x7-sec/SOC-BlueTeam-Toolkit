import datetime

def run_playbook(incident_type, affected_user, affected_host, attacker_ip, malicious_url, mitre_id):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print("\n" + "="*60)
    print(f"🚨 EXECUTING AUTOMATED SOC PLAYBOOK: {incident_type}")
    print("="*60)
    
    # Containment (Бөгөттөө) кадамдары
    actions = [
        f"[CONTAINMENT 1] Isolating host '{affected_host}' via EDR...",
        f"[CONTAINMENT 2] Disabling compromised AD account '{affected_user}'...",
        f"[CONTAINMENT 3] Blocking Attacker IP '{attacker_ip}' on Perimeter Firewall...",
        f"[CONTAINMENT 4] Sinkholing C2 Domain '{malicious_url}' on DNS Server..."
    ]
    for act in actions:
        print(f"  ✅ {act}")
        
    # Расмий отчет түзүү
    report = f"""# 🛡️ SECURITY INCIDENT RESPONSE REPORT
- **Incident ID:** INC-{datetime.datetime.now().strftime("%Y%m%d")}-001
- **Timestamp:** {timestamp}
- **Severity:** CRITICAL
- **MITRE ATT&CK:** {mitre_id}

## 1. Executive Summary
A multi-stage cyberattack ({incident_type}) targeting user `{affected_user}` on workstation `{affected_host}` was detected and contained by SOC Tier 1/2.

## 2. Indicators of Compromise (IOCs)
- **Attacker IP:** `{attacker_ip}`
- **Malicious C2 URL:** `{malicious_url}`
- **Compromised Account:** `{affected_user}`

## 3. Containment & Remediation Actions Taken
1. Host `{affected_host}` isolated from corporate banking network.
2. Active Directory user `{affected_user}` disabled and active sessions revoked.
3. Malicious IP and C2 domain added to Firewall/DNS blocklists.
4. Recommended password reset and full EDR malware sweep before recovery.
"""
    with open("INCIDENT_REPORT.md", "w") as f:
        f.write(report)
    print("\n📄 Official report saved to 'INCIDENT_REPORT.md'!\n")

if __name__ == "__main__":
    run_playbook(
        incident_type="Phishing -> Brute Force -> Malware Execution",
        affected_user="a.asanov",
        affected_host="WS-FINANCE-04",
        attacker_ip="185.220.101.4",
        malicious_url="http://evil-c2-server.xyz",
        mitre_id="T1566 (Phishing), T1110 (Brute Force), T1059.001 (PowerShell)"
    )
