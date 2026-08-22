import json

from alert_loader import load_alert
from ollama_client import ask_model


print("=== AI SOC Analyst ===\n")

alert = load_alert(
    "sample_alerts/powershell_alert.json"
)

prompt = f"""
You are assisting a Tier 1 SOC analyst.

Analyse the security event below.

Determine:

- whether the event appears suspicious
- severity: Low, Medium, High or Critical
- relevant MITRE ATT&CK techniques
- evidence supporting your assessment
- possible benign explanations
- recommended investigation steps

Do not claim something is malicious unless the evidence supports it.

Security Event:

{json.dumps(alert, indent=2)}
"""

analysis = ask_model(prompt)

print(analysis)