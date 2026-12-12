---
title: "Anatomy of an AI Software Factory"
source: "Daily Dose of Data Science"
date: 2026-12-07
topic: llm-usage
tags: [coding-agents, claude-code, workflows, llm-routing, guardrails]
link: "https://blog.dailydoseofds.com/p/anatomy-of-an-ai-software-factory"
gmail_thread: "1a24d8913a83e70c"
---

## Summary

Describes an "AI software factory": a process around ordinary coding agents, modelled on a car assembly line, that lets teams run many agents in parallel without drowning in diffs. The issue also covers enforcing support-agent business rules in an engine instead of the system prompt, and cutting LLM spend with a routing layer that picks a model per request while pinning the model for multi-step tasks.

## Key takeaways

- Running several agents in parallel mostly multiplies review load; teams shipping thousands of PRs a month rely on process, turning each human correction into a deterministic check.
- Factory ideas borrowed from Toyota: written standard work per station, each station checks its own output, anyone can stop the line.
- Three collision types and fixes: physical (shared checkout) -> one git worktree per agent; logical (changes that conflict when combined) -> merge queue that re-runs checks on the combined code; self-grading -> an independent evaluator with no edit tools.
- Eight stations: Markdown ticket intake, a status ledger only the supervisor updates, a spec whose acceptance criteria name their tests, isolated worktrees, one fresh builder session per ticket, independent inspection, hooks/merge-queue gates, and per-ticket run records for improving the line. In Claude Code terms: subagent = worker, skill = procedure, hook = automatic check.
- Rules in a system prompt can be overridden by a confident user message; enforcing policies in code (select applicable policies per turn, review the draft before sending) is more reliable.
- Model routing classifies each prompt and sends routine work to cheap models and hard work to strong ones (Coinbase reported cache hit rate going from 5% to 60% and spend nearly halved). Pin the chosen model per session ID ("model affinity") so multi-call agent tasks keep context and prompt-cache hits; share the pin via Redis across replicas.

## Links

- [Parlant](https://github.com/emcie-co/parlant) — Apache-2.0 Python framework for customer-facing support and sales agents that you build and manage through your own coding agent; the README highlights a dashboard for testing, hosting and monitoring agents, a dashboard CLI and starter scaffolds.
- [Plano](https://github.com/katanemo/plano) — Open-source proxy and data plane for AI agents that takes LLM routing, agent orchestration, observability and guardrails out of application code and into configuration.

## Packages and tools

- [Parlant](https://github.com/emcie-co/parlant) — Open-source engine for customer-facing agents that turns business rules into policies, feeds the model only the policies relevant to each turn and checks the draft reply against them; version 4 adds coding-agent quickstart prompts. · area: ai-llm
- [Plano](https://github.com/katanemo/plano) — Open-source LLM routing proxy configured in YAML: model, alias and preference-based routing, cost-aware selection from a pricing catalog, session-pinned model affinity (optionally shared via Redis) and a `planoai obs` cost console; installs with `pip install planoai`. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; the factory maps subagents to workers, skills to procedures and hooks to automatic checks. · area: ai-llm
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Agent that talks to any OpenAI-compatible endpoint, pointed at Plano in the routing demo. · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Single API key in front of many model providers, used as Plano's upstream in the demo. · area: ai-llm
- [Redis](https://redis.io/) — Shared store for Plano's model-affinity pins across multiple replicas. · area: databases-orms

## Worth learning next

- Git worktrees plus hooks for running parallel coding agents on one Node.js repo.
- Prompt caching economics and how model switching invalidates the cache.
- An LLM gateway/proxy in front of all model calls (routing, cost tracking, fallbacks).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/anatomy-of-an-ai-software-factory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24d8913a83e70c)
