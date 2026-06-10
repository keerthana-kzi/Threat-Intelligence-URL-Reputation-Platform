from vt_checker import get_url_report
from report_generator import generate_report

url = input("Enter URL: ")

data = get_url_report(url)

stats = data["data"]["attributes"]["last_analysis_stats"]

malicious = stats["malicious"]

if malicious >= 10:
    risk = "HIGH"
elif malicious >= 1:
    risk = "MEDIUM"
else:
    risk = "LOW"

report = f"""
===== URL ANALYSIS REPORT =====

Malicious : {stats['malicious']}
Suspicious: {stats['suspicious']}
Harmless  : {stats['harmless']}
Undetected: {stats['undetected']}

Risk Level: {risk}
"""

print(report)

generate_report(report)