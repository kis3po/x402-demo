#!/usr/bin/env python3
"""Pay-per-call QR generation via x402 (imgtool-x402).

Usage:
    export WALLET_PK=0x...        # Base wallet with a little USDC
    pip install x402 x402-httpx
    python qr_demo.py "https://example.com"
"""
import os
import sys
import httpx
from x402.httpx import X402Client

ENDPOINT = "https://imgtool-x402.rhuman.net/api/qr"  # $0.001 per call

def main():
    text = sys.argv[1] if len(sys.argv) > 1 else "https://x402.org"
    pk = os.environ.get("WALLET_PK")
    if not pk:
        # Without a wallet we can still show the 402 challenge
        r = httpx.post(ENDPOINT, json={"text": text, "format": "png"})
        print("HTTP", r.status_code)
        print("Payment challenge:", r.text)
        return
    client = X402Client(private_key=pk)
    r = client.post(ENDPOINT, json={"text": text, "format": "png"})
    r.raise_for_status()
    data = r.json()
    print("Paid $0.001 USDC. Result:", data)
    # data contains the QR image (base64 PNG or URL depending on format)

if __name__ == "__main__":
    main()
