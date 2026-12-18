#!/usr/bin/env python3
"""Pay-per-call SEO meta-tag extraction via x402 (metatool).

Usage:
    export WALLET_PK=0x...
    pip install x402 x402-httpx
    python meta_extract.py https://example.com
"""
import os
import sys
import httpx
from x402.httpx import X402Client

ENDPOINT = "https://metatool.rhuman.net/api/meta"  # $0.001 per call

def main():
    url = sys.argv[1] if len(sys.argv) > 1 else "https://x402.org"

    pk = os.environ.get("WALLET_PK")
    if not pk:
        r = httpx.post(ENDPOINT, json={"url": url})
        print("HTTP", r.status_code)
        print("Payment challenge:", r.text)
        return

    client = X402Client(private_key=pk)
    r = client.post(ENDPOINT, json={"url": url})
    r.raise_for_status()
    print("Meta tags (paid $0.001 USDC):")
    print(r.json())

if __name__ == "__main__":
    main()
