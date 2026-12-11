---
title: "How Ramp builds with AI"
source: "The Pragmatic Engineer"
date: 2026-12-02
topic: llm-usage
tags: [coding-agents, ai-code-review, llm-cost, inference, engineering-culture]
link: "https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai"
---

## Summary

Podcast notes with Ramp's CTO and Head of Applied AI on how the fintech built its own AI infrastructure: an in-house coding agent and cloud dev environment (Inspect), a managed agent platform (Laminar), a model router, and agent-driven code review. The 12 takeaways cover model routing and cost control, how AI review is set up, why they stopped fine-tuning, and how team structure and performance reviews are changing.

## Key takeaways

- The CTO merges 100-300 PRs a month, many from coding-agent automations doing work that used to be delegated.
- Mix of frontier API providers plus self-hosted smaller models (embeddings, re-rankers, small LLMs on SGLang/vLLM) on managed and cloud GPUs.
- Flex/batch-style tiers without guaranteed time-to-first-token are effectively half price off-peak; Ramp switches to them automatically.
- AI spend is long-tailed: a few features/users/models drive most cost, so a handful of targeted changes (e.g. routing to a much cheaper model) beat many small tweaks.
- AI code review thoroughness trades off against token spend; "Review Buddy" (reviews) and "Stamp Buddy" (decides if a human is needed) are the same agent in different setups.
- They stopped most fine-tuning: it has to be redone per model generation, muddies what data went in, and can push models out of distribution. Kept only for high-volume, durable-edge cases.
- No engineering manager role; player/coach leads who code. Performance reviews weight business impact over PR counts.

## Worth learning next

- Building an LLM gateway/router in Node.js with provider failover and per-feature cost tracking.
- vLLM or SGLang for self-hosting embedding and re-ranking models.
