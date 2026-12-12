---
title: "6 Parallelism Strategies for LLM Inference in Production"
source: "Daily Dose of Data Science"
date: 2026-10-13
topic: ai-engineering
tags: [model-parallelism, inference-serving, gpu, agent-memory, knowledge-graphs]
link: "https://blog.dailydoseofds.com/p/6-parallelism-strategies-for-llm"
gmail_thread: "1a13286769aa6621"
---

## Summary

A three-part issue. The main piece explains the six ways to spread LLM inference across GPUs (data, tensor, pipeline, context, expert and hybrid parallelism) and how to choose based on a measured bottleneck. It also covers schema-guided agent memory (typed entities and edges for knowledge-graph memory, as in Zep's Graphiti) and briefly an open-source router that exposes many coding-agent harnesses behind one OpenAI Responses-compatible interface.

## Key takeaways

- Multiple GPUs don't share a memory pool; every parallelism strategy trades local memory/compute limits for interconnect traffic.
- Data parallelism = full replicas for throughput (doesn't help a model that won't fit); tensor parallelism splits matrices inside layers (needs the fastest links); pipeline parallelism splits layer groups (needs micro-batching to avoid idle stages).
- Context parallelism: split long prompts across GPUs to cut TTFT in prefill, or split KV history during decode to raise cache capacity; expert parallelism places MoE experts on different GPUs, with routing and load imbalance costs.
- Decision rule: weights don't fit -> tensor/pipeline; long prompts or KV capacity -> context parallelism; MoE -> expert parallelism; replica meets latency but requests queue -> add data-parallel replicas. Re-measure memory, TTFT and TPOT after each change.
- Agent memory built by letting the LLM invent entity types collapses into generic labels and "RELATES_TO" edges; define entity and edge types up front (e.g. Pydantic models with source/target constraints) so invalid relationships can't be stored.
- Keep schemas small (start with 3-4 entity and edge types, cap around 10) and use temporal resolution so outdated facts are invalidated but kept as history.

## Links

### An OpenRouter for agent harnesses

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — A self-hosted, Apache-2.0 server that implements the Unified Harness Protocol so a product can run tasks on many agent harnesses through one API. It handles sessions, streaming progress, files, cancellation and harness switching, uses your own provider keys, and lists about 30 supported harnesses including Codex, Claude Code, Hermes, DeepSeek Harness, OpenCode, Gemini CLI, Aider and OpenHands.

### Schema-guided agent memory

- [Graphiti](https://github.com/getzep/graphiti) — Zep's open-source Python framework for temporal context graphs that agents can query. It ingests data as episodes, extracts entities and relationships with validity windows, and marks outdated facts invalid instead of deleting them, so both current and historical state can be searched.

## Packages and tools

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Open-source server for the Unified Harness Protocol that runs Codex, Claude Code, Hermes and other agent harnesses behind one OpenAI Responses-compatible interface · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Zep's temporal knowledge-graph library for agent memory, with Pydantic-defined entity and edge types, entity and fact resolution, and temporal windowing · area: ai-llm
- [Pydantic](https://docs.pydantic.dev/) — Python data validation library; typed models with docstrings define the entity and edge schema that guides memory extraction · area: data-validation
- [OpenRouter](https://openrouter.ai/) — Unified API across many LLM providers, used as the analogy for what HarnessRouter does for agent harnesses · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, one of the harnesses HarnessRouter can run · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, another harness reachable through HarnessRouter · area: ai-llm

## Worth learning next

- How vLLM configures tensor and pipeline parallelism, and reading TTFT/TPOT metrics.
- Temporal knowledge graphs for agent memory (Graphiti) vs plain vector memory.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/6-parallelism-strategies-for-llm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13286769aa6621)
