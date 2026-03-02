import requests
import json

apis = {
    "VSRR Provisional": "https://data.cdc.gov/resource/xkb8-kh2a.json?$limit=2",
    "Drug Overdose by County": "https://data.cdc.gov/resource/rpvx-m2md.json?$limit=2",
    "Deaths by Drug Type": "https://data.cdc.gov/resource/95ax-ymtc.json?$limit=2",
    "Provisional by Specific Drugs": "https://data.cdc.gov/resource/8hzs-zshh.json?$limit=2",
}

for name, url in apis.items():
    response = requests.get(url, timeout=10)
    data = response.json()
    print(f"\n=== {name} ===")
    print(f"All fields: {list(data[0].keys())}")
    print(json.dumps(data[0], indent=2))