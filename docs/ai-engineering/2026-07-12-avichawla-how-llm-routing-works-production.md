---
title: "How LLM Routing Actually Works in Production"
source: "Daily Dose of Data Science"
date: 2026-07-12
topic: ai-engineering
tags: [llm-routing, prompt-caching, agent-costs, llm-gateway, model-selection]
link: "https://blog.dailydoseofds.com/p/how-llm-routing-actually-works-in"
gmail_thread: "19f5708b93a40698"
---

## Summary

Framed as an interview question: you add a router that sends easy agent calls to a model 15x cheaper, the router works, yet the bill does not drop. The answer is prompt caching. An agent task is a chain of calls that resend a growing context, cached input costs about 90% less than fresh input, and the cache belongs to one model, so switching models mid-task re-bills the whole context at cold rates. The issue lays out a four-stage production routing layer (guardrail filter, small router model, cost-based selection policy, model affinity) and points to the open-source Plano proxy that implements it, which the authors say halved usage on their own agent.

## Key takeaways

- Route once per task, not once per call: a cache-warm expensive model can cost less than a cache-cold cheap one, so pin the chosen model to a session id and only re-route when the task changes.
- A production router has four stages: a guardrail check (with logging and tracing from that point on), a tiny router model that infers domain and action, a selection policy that picks cheapest or fastest from live pricing catalogs with a runner-up as fallback, and model affinity.
- The router model must be very small (here Arch-Router at 1.5B parameters), because a routing decision that costs as much as the call it routes saves nothing.
- Keeping routing rules in one config file (preferences written in plain English) means models and policies can change without touching agent code, and a per-request cost column shows which model answered and what it cost.

## Links

- [Plano on GitHub](https://github.com/katanemo/plano) — Open-source proxy between an agent and model providers that implements guardrails, preference-based routing, cost-aware selection and session affinity from one YAML file. (not read: fetch limit)
- [Arch-Router-1.5B (Hugging Face)](https://huggingface.co/katanemo/Arch-Router-1.5B) — Katanemo's small routing model trained on developer preference data to map requests to routes. (not read: fetch limit)
- The issue's full write-up of the pipeline and the list of earlier crash courses (MCP, agentic systems, RAG, quantization, conformal prediction, causal inference, federated learning, model compression) are only linked through tracking redirects. (not read: failed)

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Local LLM routing proxy with guardrails, router model, cost policy, model affinity and a cost-per-request console. · area: ai-llm
- [Arch-Router](https://huggingface.co/katanemo/Arch-Router-1.5B) — 1.5B routing model trained on human preference data. · area: ai-llm
- [Transformer Lab](https://github.com/transformerlab/transformerlab-app) — Open-source platform for training and evaluating models across local machines and GPU clusters (LoRA, DPO, Slurm, SkyPilot); sponsor slot in the issue. · area: ai-llm

## Worth learning next

- How provider prompt caching works (prefix matching, TTLs, cache-write versus cache-read pricing) and how to measure cache hit rate per agent session.
- Implementing session-sticky routing in a Node.js LLM gateway, with the pin stored in Redis so multiple replicas agree.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-llm-routing-actually-works-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5708b93a40698)
