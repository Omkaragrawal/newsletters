---
title: "Preloading Knowledge Into a Model Instead of Retrieving It"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-08-24
topic: ai-engineering
tags: [kv-cache, rag, agent-harness, context-engineering, llm-cost, prompt-caching]
link: "https://blog.dailydoseofds.com/p/preloading-knowledge-into-a-model"
gmail_thread: "1a034c725e223e16"
---

## Summary

Two pieces. The first introduces three new parts of the RAG Systems course on preloading (cache-augmented generation): let the model read the knowledge base once, store the KV cache, and have every query skip retrieval and prefill. It explains why prefill dominates the bill, why the advertised context window isn't the usable one, why most KV-cache compression methods don't work for preloading, and the modular and trained variants. The second, written with TrueFoundry, explains how the agent harness (not the model) drives token cost, using the MIT-licensed TrueForge harness as the example: deferred tool loading, offloading large tool results to disk, subagents, Code Mode scripts and compaction, plus a benchmark where it used about 40% of Claude Managed Agents' tokens for the same success rate.

## Key takeaways

- Prefill is the hidden cost of RAG: 16,000 input tokens on a 14B model on an NVIDIA L20 takes over 5.5 seconds before the first output token, and attention cost grows roughly quadratically with input length. Preloading reads the corpus once and serves queries from a stored KV cache; provider caching (Gemini, Claude) cuts input cost by up to 90%.
- Preloading limits: models that accept 128K tokens can degrade from around 32K on inference-heavy tasks; most KV-cache compression needs the query at compression time, which defeats preloading; caching passages separately hits cross-attention problems.
- An agent that costs too much is usually a harness problem: a 50,000-token tool result left in context at step 4 is re-read 15 more times by step 19, about 800,000 input tokens for one response.
- Harness levers that cut tokens: defer tool schemas (list_tools, get_tool_info, call_tool on demand) so unused tools never enter the prompt; write large tool results to a sandbox file and keep a preview plus path; give per-item work to subagents that return summaries; join data inside a Code Mode script so raw records never pass through the model; compact history past about 50,000 tokens into a structured summary.
- Keep credentials out of the sandbox: generated code calls tools through the harness, which attaches the stored credentials, and approval gates still apply to tool calls made from scripts.
- Harness choice moves benchmarks as much as the model: LangChain took deepagents-cli from 52.8% to 66.5% on Terminal Bench 2.0 with the same model; on 14 Enterprise-Bench tasks, TrueForge, Claude Managed Agents and deepagents tied on success, but TrueForge used about 40% and under 25% of their tokens and finished faster.

## Links

### Preloading (course)

- [Preloading knowledge into a model instead of retrieving it](https://blog.dailydoseofds.com/p/preloading-knowledge-into-a-model) — The issue on the web, linking to Parts A (naive preloading, effective length, provider economics), B (compressed preloading, query-agnostic requirement) and C (modular and trained preloading, production) of the paid course. (not read: fetch limit)
- [Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks](https://arxiv.org/abs/2412.15605) — Background paper on the preloading idea: load the corpus into the context and cache it instead of retrieving per query (not linked in the issue; added as the original source of the technique). (not read: fetch limit)

### Agent harness and token cost

- [Improving Deep Agents with harness engineering](https://blog.langchain.com/improving-deep-agents-with-harness-engineering) — LangChain's write-up of moving deepagents-cli from outside the top 30 to rank 5 on Terminal Bench 2.0 by changing only the harness. (not read: fetch limit)
- [Introducing TrueForge: the open-source agent harness we run in production](https://www.truefoundry.com/blog/engineering/trueforge-open-source-agent-harness/) — TrueFoundry's launch post for the harness and its docs. (not read: fetch limit)
- [TrueForge vs Claude Managed Agents benchmark](https://www.truefoundry.com/blog/engineering/trueforge-vs-claude-managed-agents-benchmark/) — The full benchmark: same model and tools, LLM judge, open grader; TrueForge on GLM-5.2 matched success at about 75% lower cost than Claude Agents on Opus 4.8. (not read: fetch limit)

## Packages and tools

- [@truefoundry/trueforge](https://www.npmjs.com/package/@truefoundry/trueforge) — MIT-licensed agent harness; runs locally with `npx @truefoundry/trueforge` on Node 22.13+ and SQLite, or hosted on Postgres and Redis via Docker Compose or Helm · area: ai-llm
- [deepagents](https://github.com/langchain-ai/deepagents) — LangChain's agent harness library with planning, a virtual filesystem and subagents · area: ai-llm
- [Daytona](https://www.daytona.io/) — Sandbox provider used for code execution, file offloading and skills · area: devops-infra

## Worth learning next

- Prompt caching and KV-cache reuse in practice: what providers cache, break-even maths, and cache invalidation when documents change.
- Building a Node.js agent loop that offloads large tool results to storage and passes only a preview and handle to the model.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/preloading-knowledge-into-a-model
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a034c725e223e16)
