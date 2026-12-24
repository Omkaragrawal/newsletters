---
title: "The Pulse: a new trend, smart model routing"
source: "The Pragmatic Engineer"
date: 2026-07-03
topic: llm-usage
tags: [model-routing, llm-gateway, ai-pricing, agent-costs, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-a-new-trend-smart-model"
gmail_thread: "19f242e11a752503"
---

## Summary

A free excerpt from an earlier The Pulse issue, written after a head of engineering asked for an "intelligent" router that sends each task to the right model as companies try to cut AI spend. Gergely surveys what exists: dedicated routers for coding work (Factory Router, Not Diamond, Augment's Prism, Morph's Model Router, Weave router), AI gateways with routing built in (OpenRouter, Kilo Gateway, Requesty, LiteLLM, Envoy AI Gateway), and the "Auto" modes in Cursor and GitHub Copilot. Factory's CEO reports very high enterprise demand and estimates hosted open models are good enough for about 60% of coding token spend. The conclusion is that smart routing will become table stakes for AI vendors.

## Key takeaways

- Token prices can differ 10-20x between an average model and a frontier one, so routing "easy" requests to cheaper or open models is the main cost lever; vendors claim 20-30% savings (Factory 20-25%, Not Diamond about 30%).
- Factory's CEO estimates hosted open models are sufficient for around 60% of coding-related token spend, and open-model usage has risen steadily for six months.
- Routers come in two shapes: harness-level routers that pick a model per session or request inside the coding tool, and gateways (OpenRouter, LiteLLM, Requesty, Kilo) where routing is one feature next to keys, failover and spend control.
- Gateway routing is not always cost-aware: Envoy AI Gateway's routing is mostly about availability, and LiteLLM's auto routing gives control at the price of manual rules.
- Check who keeps the savings: Cursor's Auto mode is fixed-price, so cheaper model picks benefit Cursor, not the customer; Copilot's Auto mode got little praise from developers asked, and its Pro plan lacks the newest models.
- Banks and other large enterprises want a routing layer mainly to control spend while keeping code quality.

## Links

- Earlier The Pulse issue this excerpt comes from, and the prior piece on companies cutting AI spending in engineering — Gergely's original reporting that led to this survey. (not read: failed)
- [Factory Router](https://factory.ai/news/factory-router) — Factory's announcement of automatic per-session model selection in its coding agent, with a claimed 20-25% cost reduction. (not read: fetch limit)
- [Not Diamond](https://www.notdiamond.ai/) — Model-routing service that auto-selects coding models, claims about 30% savings and powers OpenRouter's auto router. (not read: fetch limit)
- [Introducing Augment Prism](https://www.augmentcode.com/changelog/introducing-augment-prism-model-routing-to-reduce-cost-and-maintain-quality) — Augment Code's routing that picks a model per coding task to cut cost while keeping quality. (not read: fetch limit)
- [Morph Model Router](https://docs.morphllm.com/sdk/components/router) — An API that suggests which model from your list should handle a given prompt. (not read: fetch limit)
- [Weave router](https://github.com/workweave/router) — A token router that runs inside Codex, Claude Code and Cursor, keeping hard requests on frontier models and sending easy ones to open-source models. (not read: fetch limit)
- [OpenRouter auto router](https://openrouter.ai/) — OpenRouter's gateway with an "auto" model that analyses the prompt and picks a model, using Not Diamond underneath. (not read: fetch limit)
- [Kilo Gateway](https://kilo.ai/gateway) — Gateway that routes to the best price-per-value model, supports your own provider keys and can be used purely as a router. (not read: fetch limit)
- [Requesty](https://www.requesty.ai/) — AI gateway that routes by cost, latency and availability with extensive configuration. (not read: fetch limit)
- [LiteLLM auto routing](https://github.com/BerriAI/litellm) — Open-source proxy where you write routing rules that choose a model based on the input; more setup, more control. (not read: fetch limit)
- [Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway) — Open-source gateway on Envoy whose routing focuses more on availability than cost. (not read: fetch limit)
- [Cursor pricing (Auto mode)](https://cursor.com/pricing) — Cursor's Auto model selection is fixed-price, so savings stay with Cursor. (not read: fetch limit)
- [GitHub Copilot auto model selection](https://docs.github.com/en/copilot/concepts/models/auto-model-selection) — How Copilot's Auto mode picks a model for each request. (not read: fetch limit)

## Packages and tools

- [Factory Router](https://factory.ai/product/router) — Automatic model selection inside Factory's coding agent · area: ai-llm
- [Not Diamond](https://www.notdiamond.ai/) — Model router used by OpenRouter's auto mode · area: ai-llm
- [Augment Prism](https://www.augmentcode.com/blog/augment-prism-model-routing-to-reduce-cost-and-maintain-quality) — Augment Code's model routing for coding tasks · area: ai-llm
- [Morph Router](https://docs.morphllm.com/sdk/components/router) — Prompt-to-model recommendation API · area: ai-llm
- [Weave Router](https://github.com/workweave/router) — Drop-in proxy that picks a model per request for coding agents · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Unified LLM API with an auto router · area: ai-llm
- [Kilo Gateway](https://kilo.ai/gateway) — AI gateway with price-per-value routing and BYOK · area: ai-llm
- [Requesty](https://www.requesty.ai/) — AI gateway with cost, latency and availability routing · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Open-source LLM proxy and SDK with rule-based auto routing · area: ai-llm
- [Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway) — Open-source AI gateway built on Envoy · area: http-networking

## Worth learning next

- Put an LLM gateway (LiteLLM or similar) in front of a Node.js service and measure cost per task before and after routing.
- How to evaluate whether a cheaper model is "good enough" for a task class (evals, sampling, fallbacks on failure).

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-a-new-trend-smart-model
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f242e11a752503)
