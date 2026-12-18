# Raw x402 flow (no SDK)

## Step 1 — request without payment

```bash
curl -i -X POST https://imgtool-x402.rhuman.net/api/qr \
  -H "Content-Type: application/json" \
  -d '{"text":"https://example.com","format":"png"}'
```

Response: `HTTP 402` with body:

```json
{
  "error": "Payment required",
  "accepts": [{
    "scheme": "exact",
    "network": "eip155:8453",
    "maxTimeoutSeconds": 300,
    "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
    "amount": "1000",
    "extra": {"name": "USDC", "version": "2"}
  }],
  "payTo": "0x5E5372b5024F87F51Db85dE59Bf72ED71587AD14"
}
```

`amount: "1000"` = 1000 atomic units of USDC (6 decimals) = **$0.001**.

## Step 2 — sign the payment

The `exact` scheme uses an EIP-3009 `transferWithAuthorization` signature from your
Base wallet: sign `{from, to: payTo, value: 1000, validAfter, validBefore, nonce}`.

## Step 3 — retry with X-PAYMENT

Base64-encode the payment payload (JSON with `x402Version`, `payload.signature`, etc.)
and send it in the `X-PAYMENT` header:

```bash
curl -X POST https://imgtool-x402.rhuman.net/api/qr \
  -H "Content-Type: application/json" \
  -H "X-PAYMENT: <base64 payload>" \
  -d '{"text":"https://example.com","format":"png"}'
```

The server verifies the signature and settles on-chain via a facilitator, then
returns `HTTP 200` with the result.

Tip: use the official `x402` SDKs (Python/TypeScript) or CDP AgentKit — they do
steps 2–3 automatically.
