#!/usr/bin/env python3
"""Pay-per-call image conversion via x402 (imgtool-x402).

Usage:
    export WALLET_PK=0x...
    pip install x402 x402-httpx
    python image_convert.py input.png WEBP 800
"""
import os
import sys
import base64
import httpx
from x402.httpx import X402Client

ENDPOINT = "https://imgtool-x402.rhuman.net/api/process"  # $0.001 per call

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "input.png"
    fmt = sys.argv[2] if len(sys.argv) > 2 else "WEBP"
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 800

    with open(src, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode()

    payload = {"image": img_b64, "format": fmt, "width": width, "quality": 80}

    pk = os.environ.get("WALLET_PK")
    if not pk:
        r = httpx.post(ENDPOINT, json=payload)
        print("HTTP", r.status_code)
        print("Payment challenge:", r.text)
        return

    client = X402Client(private_key=pk)
    r = client.post(ENDPOINT, json=payload)
    r.raise_for_status()
    out = r.json()
    with open(f"out.{fmt.lower()}", "wb") as f:
        f.write(base64.b64decode(out["image"]))
    print(f"Saved out.{fmt.lower()} (paid $0.001 USDC)")

if __name__ == "__main__":
    main()
