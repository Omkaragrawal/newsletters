---
title: "How to Reduce LLM Costs by 50-60% Using Model Routing"
source: "Daily Dose of Data Science"
date: 2026-07-06
topic: ai-engineering
tags: [llm-routing, llm-cost, llm-gateway, prompt-caching, agents]
link: "https://blog.dailydoseofds.com/p/how-to-reduce-llm-costs-by-50-60"
gmail_thread: "19f3492752f6f414"
---

## Summary

A hands-on walkthrough of putting an LLM routing layer in front of an agent so the application never names a model. It opens with Coinbase's experience (routing each prompt to the right model and defaulting to cheaper ones lifted cache hit rate from 5% to 60% and nearly halved spend while usage grew), then sets up the open-source Plano proxy in front of Hermes Agent via OpenRouter. It explains the routing modes, the model-affinity fix for multi-call agent tasks, and cost-aware selection between equally capable models.

## Key takeaways

- Route per task, but pin per session: an agent task makes many calls, and if each is classified separately the model can switch mid-task, losing earlier reasoning and invalidating the prompt cache; pass a session id header (`X-Model-Affinity`) so later calls stick to the first model (10-minute default pin, Redis-backed for multiple replicas).
- Three routing modes: exact model names, aliases (`fast-model`, `reasoning-model`) mapped in config so swapping providers is a one-line change, and preference-aligned routing where plain-English descriptions decide the model.
- Preference routing in practice: a conceptual Python question went to gpt-4o-mini while "implement a Redis-backed rate limiter middleware" went to claude-sonnet-4.5, with no branching code in the agent.
- `selection_policy: prefer: cheapest` reorders candidates by live token pricing and keeps the pricier model as a fallback if the cheap one fails.
- Coinbase's numbers: cache hits 5% to 60% and spend nearly halved by matching prompts to models and defaulting cheap.

## Links

- [Plano on GitHub](https://github.com/katanemo/plano) — Open-source AI-native proxy and data plane for agents that handles model routing, aliases, affinity and observability from a single YAML config. (not read: fetch limit)

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Open-source LLM routing proxy with preference-aligned routing, model aliases, session affinity and cost-aware selection; installed as `planoai`. · area: ai-llm
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Nous Research's agent; pointed at Plano as a custom OpenAI-compatible endpoint. · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Single API key and endpoint for many model providers. · area: ai-llm
- [Redis](https://github.com/redis/redis) — Shared store for Plano's session pins across replicas. · area: databases-orms

## Worth learning next

- Put an OpenAI-compatible gateway in front of a Node.js service and measure cost and cache hit rate before and after alias plus preference routing.
- Learn how provider prompt caching works, so routing decisions don't silently destroy cache hits.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-reduce-llm-costs-by-50-60
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f3492752f6f414)
