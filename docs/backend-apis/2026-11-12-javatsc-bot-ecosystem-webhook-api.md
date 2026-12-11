---
title: "Day 85: Bot Ecosystem - Designing the API for External Bots"
source: "Build Discord With Java (javatsc)"
date: 2026-11-12
topic: backend-apis
tags: [webhooks, circuit-breaker, hmac, timeouts, fault-isolation]
link: "https://javatsc.substack.com/p/day-85-bot-ecosystem-designing-the"
---

## Summary

Designs the outbound side of a chat platform's bot API: webhooks for events and synchronous slash-command interactions. The focus is isolating hundreds of third-party bots from each other so one hung bot cannot exhaust shared delivery capacity or leave users waiting forever, using per-bot circuit breakers, a hard ack deadline with deferred responses, and signed webhooks with replay protection.

## Key takeaways

- Naive fan-out (loop and POST to each bot) lets one down bot burn TCP connect timeouts on shared workers and degrade every other bot.
- One circuit breaker per bot, shared between webhook delivery and interaction calls (they reflect the same health); in tests, a hung bot's circuit opened after 10 failures and its remaining queued deliveries failed fast while the healthy bot was unaffected.
- A single failed half-open trial should reopen the circuit immediately; the trial already answered "still broken".
- Enforce interaction deadlines with a real socket read timeout (3 seconds, matching Discord); slow and hung bots look identical and both fail. Bots that need longer ack within the window and send a deferred follow-up correlated by a token.
- Sign webhooks with HMAC-SHA256 over timestamp + raw body (the Stripe/GitHub shape) and reject old timestamps to block replays.
- Monitor per-bot circuit state, ack vs deferred vs timeout rates, tail (not mean) delivery latency, and deferred acks that never get a follow-up. Consider per-bot in-flight limits in addition to breakers.

## Worth learning next

- Building a webhook delivery service in Node.js with per-tenant queues, retries and HMAC signing.
- Persisting in-flight interaction/webhook state so it survives restarts.
