---
title: "AI Agents Can Think. Now They Can Pay."
source: "ByteByteGo"
date: 2026-09-28
topic: backend-apis
tags: [payments, http-402, agents, protocols, micropayments]
link: "https://blog.bytebytego.com/p/ai-agents-can-think-now-they-can"
gmail_thread: "1a0e8a97eef1e4d3"
---

## Summary

A deep dive on the Machine Payments Protocol (MPP), co-authored by Stripe and Tempo and submitted to the IETF as the Payment HTTP Authentication Scheme, which lets AI agents pay for APIs without signups or API keys. A server answers 402 Payment Required with a Challenge in a `WWW-Authenticate: Payment` header; the agent retries with a Credential in `Authorization: Payment`; the server returns the resource with a `Payment-Receipt` header. Sessions with signed IOUs make sub-cent payments viable by settling once at the end. The post also covers what disappears without accounts (identity, abuse control, refunds) and the spec's guardrails. Two sponsor blocks (an AI SRE ebook and a webinar) are included.

## Key takeaways

- Never perform side effects for an unpaid request: the 402 response should only record the Challenge, and Credentials are single-use.
- On failed verification return a fresh 402 with a structured problem type (payment-insufficient, payment-expired, verification-failed, invalid-challenge), not 401.
- Put spending limits in the signing key, not the agent's reasoning: per-period cap, expiry, allowed recipients, one revocable key per deployment.
- Clients must verify amount, recipient, currency and expiry from the signed payload and ignore the human-readable description.
- Never log Credentials or echo them in errors; they are bearer instruments for real money.
- Micropayments work by escrowing a deposit, paying each request with a signed IOU checked in milliseconds, and claiming the total in one settlement.
- Payment is not identity: agent identity (signed requests) and disputes are separate layers, and MPP defines no refund flow.

## Links

- [AI Agents Can Think. Now They Can Pay.](https://blog.bytebytego.com/p/ai-agents-can-think-now-they-can) — the post itself; its references to the MPP overview, protocol, HTTP 402 and sessions docs, Stripe docs and Cloudflare Radar bot-traffic data were tracking redirects that could not be resolved.

## Worth learning next

- HTTP authentication schemes and the 402 status code.
- Idempotency and single-use tokens for payment APIs.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ai-agents-can-think-now-they-can
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e8a97eef1e4d3)
