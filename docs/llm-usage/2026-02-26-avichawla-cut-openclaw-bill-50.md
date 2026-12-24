---
title: "Cut OpenClaw Bill by 50%"
source: "Daily Dose of Data Science"
date: 2026-02-26
topic: llm-usage
tags: [llm-routing, ai-cost, agent-gateway, cost-optimization, openclaw]
link: "https://blog.dailydoseofds.com/p/cut-openclaw-bill-by-50"
gmail_thread: "19c964e59b255983"
---

## Summary

A hands-on post on cutting an agent's model bill by routing each prompt to the model that suits it, instead of sending everything to one expensive model. It puts the open-source Plano proxy between OpenClaw and the providers, uses preference-aligned routing (powered by the small Arch-Router model) configured in plain English, and shows the setup steps and a trace of a coding prompt routed to Claude rather than the cheaper model.

## Key takeaways

- The cost-vs-quality trade-off only exists if every prompt uses the same model; a routing layer classifies each prompt and sends simple ones to cheap, fast models and hard ones to capable, expensive ones.
- Route by task preference, not benchmark scores: e.g. conversation and agentic chat to Kimi K2.5, code, testing and reasoning to Claude Opus, with the preferences written as plain-language descriptions in config.
- Arch-Router (1.5B) matches a query to configured domains and action types, so new routes or models can be added without retraining the router.
- Integration needs no agent code changes: point the agent at an OpenAI-compatible base URL on the proxy (here `http://127.0.0.1:12000/v1`), give a dummy API key (the proxy holds real provider keys) and set the context window to at least 128k tokens.
- Run the proxy with tracing on so you can see how each prompt was classified and which model served it before trusting the routing.

## Links

- [Plano on GitHub](https://github.com/katanemo/plano) — An AI-native gateway between agent apps and models that handles routing (by model name, alias or automatic preference), adding agents by config, OpenTelemetry traces without extra instrumentation, and moderation and memory filters.
- [Arch-Router-1.5B on Hugging Face](https://huggingface.co/katanemo/Arch-Router-1.5B) — Model card for the compact router that maps a query to user-defined domains and actions and then to the preferred model; mappings are explicit config, so routes change without retraining.

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Open-source (Apache 2.0) AI proxy for routing, orchestration, guardrails and observability. · area: ai-llm
- [Arch-Router](https://huggingface.co/katanemo/Arch-Router-1.5B) — 1.5B preference-aligned routing model behind Plano. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal agent whose LLM backend is pointed at the proxy; `openclaw doctor` checks the setup. · area: ai-llm

## Worth learning next

- Put an OpenAI-compatible routing proxy in front of an LLM feature in a Node.js service and compare cost and quality per route.
- How routers are evaluated: preference matching vs benchmark-based routing, and fallbacks when the router misclassifies.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/cut-openclaw-bill-by-50
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c964e59b255983)
