#!/usr/bin/env python3
"""
Generates browser-specific blocking rules from domains.txt.
Run this locally whenever domains.txt changes: python3 build_rules.py
No network access required or performed - fully offline/local build.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE, "domains.txt")) as f:
    domains = [
        line.strip()
        for line in f
        if line.strip() and not line.strip().startswith("#")
    ]

RESOURCE_TYPES = [
    "script", "image", "xmlhttprequest", "sub_frame",
    "media", "font", "stylesheet", "ping", "other"
]

# ---- Chrome / Edge: declarativeNetRequest static ruleset ----
dnr_rules = []
for i, domain in enumerate(domains, start=1):
    dnr_rules.append({
        "id": i,
        "priority": 1,
        "action": {"type": "block"},
        "condition": {
            "urlFilter": f"||{domain}^",
            "resourceTypes": RESOURCE_TYPES
        }
    })

chrome_path = os.path.join(BASE, "chrome-edge", "rules", "ads-rules.json")
with open(chrome_path, "w") as f:
    json.dump(dnr_rules, f, indent=2)

# ---- Firefox: plain domain list consumed by background.js webRequest listener ----
firefox_path = os.path.join(BASE, "firefox", "rules", "ads-rules.json")
with open(firefox_path, "w") as f:
    json.dump({"blockedDomains": domains}, f, indent=2)

print(f"Wrote {len(dnr_rules)} DNR rules to {chrome_path}")
print(f"Wrote {len(domains)} domains to {firefox_path}")
