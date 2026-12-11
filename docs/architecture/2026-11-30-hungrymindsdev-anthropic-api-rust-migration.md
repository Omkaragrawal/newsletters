---
title: "How Anthropic Migrated Its API to Rust Without Downtime"
source: "Hungry Minds"
date: 2026-11-30
topic: architecture
tags: [migration, shadow-traffic, rust, zero-downtime, digest]
link: "https://hungrymindsdev.substack.com/p/how-anthropic-migrated-its-api-to"
---

## Summary

Weekly engineering digest led by Anthropic's migration of its Messages API from Python to Rust. Instead of trusting a ported test suite, the team shadowed real traffic through both paths and compared checkpoints. Other items cover zero-downtime DB migration with a routing pin (LinkedIn), a quadratic webhook handler that saturated an autoscaler (Sentry), AWS Lambda's 30-minute timeout and a fetch timeout tip.

## Key takeaways

- A ported test suite can pass while both code and assertions changed together; Anthropic found 100+ weakened assertions across about 700 integration tests.
- Shadow traffic: run requests through old and new paths, compare checkpoints before and after the model call, call the model once and replay its output to the new path, and avoid double-counting billing and rate limits.
- Record the shape and location of differences, not customer content; agents reproduced discrepancies in sandboxes and engineers reviewed fixes. Result: about 70% less CPU per request in one region and about 20% lower median time to first token.
- LinkedIn's "database pin" is a self-expiring routing pin that keeps read-after-write consistency while cutting live data over from Oracle to MySQL.
- Sentry traced a pegged autoscaler to a webhook handler doing quadratic cross-service lookups, potentially millions of RPC calls per event.
- AWS Lambda on-demand max timeout went from 15 to 30 minutes (longer runs hold concurrency longer). Node tip: use `AbortSignal.timeout()` on `fetch` and check `response.ok`, because fetch does not reject on 4xx/5xx.

## Worth learning next

- Shadow/dark-launch traffic comparison for rewriting a Node.js service, including side-effect suppression.
- Read-after-write consistency strategies during database cutovers (dual writes, routing pins, CDC).
