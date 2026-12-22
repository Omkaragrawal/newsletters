---
title: "LLM Routing Can Cost More Than Not Routing"
source: "Daily Dose of Data Science"
date: 2026-09-08
topic: ai-engineering
tags: [llm-routing, prompt-caching, agent-costs, model-selection, llm-gateway]
link: "https://blog.dailydoseofds.com/p/llm-routing-can-cost-more-than-not"
gmail_thread: "1a07d920a37f2d4c"
---

## Summary

A partner piece (DigitalOcean) on routing requests to the cheapest capable model. It explains why do-it-yourself routers often fail (double inference, general models misreading terse coding requests, stale routing rules, and cache loss when switching models mid-session), then shows an infrastructure-level router built on the open-source Plano proxy with a small fine-tuned routing model, live cost/latency ranking and session pinning.

## Key takeaways

- Inside an agent loop, a naive per-request router can cost more than one model for the whole session, because switching models throws away the provider's prefix cache and the next model re-reads the full history at full price.
- Pin a model per session (here via an `X-Model-Affinity` header): in a 15-turn loop where about 90% of input is a repeated prefix, affinity cut input cost by 45% to 80%, and it also avoids tool-call format changes that break the agent's parser.
- Blended pricing example: 70% of traffic at $0.10 and 30% at $3 per million tokens gives about $0.97 instead of $3.
- A small model fine-tuned only for routing (Katanemo's 1.5B Arch-Router) beat a frontier model on routing accuracy and ran 28x faster; prompting a general model to classify is the weak point of DIY routers.
- Short follow-ups like "fix this" carry no intent on their own; the router must read conversation history.
- Rank candidate models by live price and latency (latency can swing 2 to 3x across a day) and keep an ordered fallback list for down or rate-limited models.
- Write specific task descriptions, because they become part of the routing prompt; a high fallback rate means descriptions are too vague. Evaluate router changes on a dataset with an LLM judge before shipping.

## Links

- [LLM Routing Can Cost More Than Not Routing](https://blog.dailydoseofds.com/p/llm-routing-can-cost-more-than-not) — The issue itself; links to DigitalOcean's Inference Router and the Honeycomb observability masterclass are sponsor redirects and are left out.

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Open-source AI proxy that runs intent routing and model selection in front of LLM providers · area: ai-llm
- [Arch-Router](https://huggingface.co/katanemo/Arch-Router-1.5B) — 1.5B model fine-tuned to match conversations to route descriptions and emit JSON · area: ai-llm
- [Prometheus](https://prometheus.io) — Metrics system the router reads latency data from · area: observability
- [OpenTelemetry](https://opentelemetry.io) — Instrumentation standard mentioned in the sponsor's observability course · area: observability

## Worth learning next

- How provider prompt caching works (prefix match rules, TTLs) and how to keep agent prompts cache-friendly.
- Building a simple LLM gateway with per-session model pinning and fallbacks.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/llm-routing-can-cost-more-than-not
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07d920a37f2d4c)
