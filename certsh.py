#!/usr/bin/env python3
"""
Simple Subdomain Enumeration using crt.sh
"""

import requests
import argparse

def get_subdomains(domain: str):
    url = f"https://crt.sh/?q=%.{domain}&output=json"
    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        data = r.json()
        subs = set()
        for entry in data:
            name_value = entry.get("name_value", "")
            for s in name_value.split("\n"):
                s = s.strip().lower()
                if s.endswith(domain.lower()):
                    subs.add(s)
        return sorted(subs)
    except Exception as e:
        print(f"[!] Error: {e}")
        return []

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Subdomain enum via crt.sh")
    parser.add_argument("-d", "--domain", required=True, help="Target domain (e.g., example.com)")
    args = parser.parse_args()

    results = get_subdomains(args.domain)
    if results:
        print(f"[+] Found {len(results)} subdomains for {args.domain}:")
        for s in results:
            print(s)
    else:
        print("[-] No subdomains found or an error occurred.")
