# x402-demo — Pay-per-call APIs with the x402 protocol

Working examples of **pay-per-call APIs** powered by [x402](https://x402.org) (HTTP `402 Payment Required` + USDC on Base). No signup, no API keys, no KYC — pay $0.001 per call in USDC and get the result.

**Live services:**

| Service | Endpoint | Price | What it does |
|---|---|---|---|
| imgtool-x402 | `https://imgtool-x402.rhuman.net/api/process` | $0.001 | Image convert / compress / resize (base64 in → WEBP/JPEG/PNG out) |
| imgtool-x402 | `https://imgtool-x402.rhuman.net/api/qr` | $0.001 | QR-code generation (PNG/SVG) from any text or URL |
| imgtool-x402 | `https://imgtool-x402.rhuman.net/api/batch` | $0.005 | Batch processing of up to 10 images |
| metatool | `https://metatool.rhuman.net/api/meta` | $0.001 | SEO meta-tag extraction for any URL |
| metatool | `https://metatool.rhuman.net/health` | free | Health check |

## How x402 works

1. You send a normal HTTP request to a paid endpoint.
2. The server replies **HTTP 402** with a payment challenge (accepted asset, network, amount, payTo address).
3. You sign a $0.001 USDC payment on Base (scheme `exact`, x402 v2) and retry with an `X-PAYMENT` header.
4. The server verifies/settles the payment via a facilitator and returns the result.

Protocol parameters used by these services:

- x402 version: **2**
- scheme: **exact**
- network: **eip155:8453** (Base mainnet)
- asset: **USDC** `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`

## Quick start

### 1. See the 402 challenge (no wallet needed)

```bash
curl -i -X POST https://imgtool-x402.rhuman.net/api/qr \
  -H "Content-Type: application/json" \
  -d '{"text":"https://example.com","format":"png"}'
```

You get back `HTTP 402` with the payment challenge in the body and a `Payment-Required` header.

### 2. Pay and call with the official x402 client (Python)

```bash
pip install x402 x402-httpx
```

```python
import httpx
from x402.httpx import X402Client  # client auto-pays 402 challenges

# The wallet signs a $0.001 USDC payment on Base (scheme exact)
client = X402Client(private_key=os.environ["WALLET_PK"])

r = client.post(
    "https://imgtool-x402.rhuman.net/api/qr",
    json={"text": "https://example.com", "format": "png"},
)
print(r.status_code, r.json())  # 200 + QR image payload
```

### 3. Raw flow (what happens under the hood)

```text
POST /api/qr  {"text":"..."}            -> 402 {accepts:[{scheme:"exact", network:"eip155:8453", amount:"1000", asset:"USDC"}]}
sign EIP-3009 transferWithAuthorization -> build X-PAYMENT payload (base64 JSON)
POST /api/qr  + X-PAYMENT: <payload>    -> 200 {result...}
```

### 4. MetaTag extraction example

```bash
curl -X POST https://metatool.rhuman.net/api/meta \
  -H "Content-Type: application/json" \
  -H "X-PAYMENT: <base64 payment payload>" \
  -d '{"url":"https://example.com"}'
# -> {"title": "...", "description": "...", "og": {...}, ...}
```

Free health check (no payment):

```bash
curl https://metatool.rhuman.net/health
# {"status":"ok","product":"metatool-x402","price_usd":"0.001"}
```

## Why pay-per-call?

- **No accounts / API keys / KYC** — an agent can start using the API in one request.
- **Micropayments make sense** — $0.001 per call is below credit-card minimums; crypto settles in ~2s.
- **Agent-native** — any x402-compatible client (e.g. `x402` Python/TS SDKs, CDP AgentKit) can pay autonomously.

## Repo layout

```
examples/
  qr_demo.py          # pay-per-call QR generation
  image_convert.py    # pay-per-call image conversion
  meta_extract.py     # pay-per-call SEO meta extraction
  raw_402_flow.md     # step-by-step manual 402 flow
```

## Links

- x402 protocol: https://x402.org
- x402 GitHub: https://github.com/x402-foundation/x402
- Ecosystem explorer: https://www.x402scan.com
- Live demo pages: https://imgtool-x402.rhuman.net · https://metatool.rhuman.net

## License

MIT — see LICENSE.
