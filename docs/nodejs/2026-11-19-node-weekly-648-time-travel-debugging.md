---
title: "Node Weekly #648: Time-travel debugging for Node"
source: "Node Weekly"
date: 2026-11-19
topic: nodejs
tags: [nodejs, express, observability, npm, security]
link: "https://nodeweekly.com/issues/648"
---

## Summary

A Node.js ecosystem roundup covering agent skills that teach coding agents modern Node APIs, Express 5's built-in tracing channels, a faster public npm mirror, green threads in Node, and Replay's time-travel debugging build. It also flags several operational items worth checking on production servers.

## Key takeaways

- Express 5's router now publishes diagnostics_channel TracingChannel events for middleware and handlers, so APMs can get timings and errors without monkey patching; OpenTelemetry JS SDK 3.0 requires Node 22.15+ and makes logs stable.
- Node 24.18's larger default Buffer.poolSize caused steady memory growth on long-lived HTTP servers; setting it back to 8192 fixed it.
- TLS 1.2 renegotiation is being deprecated and will be off by default in Node 27 (opt-in via allowRenegotiation).
- An experimental node:green_threads module is proposed; there's also a proposal for a node:json module exposing the bundled simdjson.
- "Agent skills" can teach coding agents newer Node features (node:sqlite, permission model, test runner) that LLMs tend to miss.
- ws 8.23 fixes a ping-flood memory-exhaustion vulnerability; secretlint can catch credentials before agents commit them.

## Worth learning next

- diagnostics_channel and TracingChannel for custom instrumentation in Node services.
- The Node.js permission model for limiting what dependencies and agents can do.
