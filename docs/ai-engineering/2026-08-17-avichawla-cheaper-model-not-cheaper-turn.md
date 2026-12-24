---
title: "A Cheaper Model Does Not Imply a Cheaper Turn"
source: "Daily Dose of Data Science"
date: 2026-08-17
topic: ai-engineering
tags: [model-routing, prompt-caching, llm-cost, kv-cache, multi-agent, prompt-engineering]
link: "https://blog.dailydoseofds.com/p/a-cheaper-model-does-not-imply-a"
gmail_thread: "1a00c4b101967d19"
---

## Summary

The main piece explains why per-prompt model routing (sending "easy" turns to a cheaper model) often raises the bill inside long agent sessions: prompt caches belong to one model, so switching mid-session forces a cold prefill of the whole transcript on the new model. It works through a 60K-token example, derives a break-even rule, and suggests switching models only where the cache is already broken (after compaction or a context reset). The issue also introduces Alook, an open-source platform that arranges coding agents as an org chart, and an eight-part template for structuring Claude prompts.

## Key takeaways

- Routing a turn to a 5x cheaper model can cost 2x more: with 60,000 warm history tokens, staying on Opus 5 costs about $0.031 (history at the 10% cache rate) while routing a 200-token instruction to Haiku 4.5 costs about $0.060 because all 60,200 tokens are prefilled cold.
- Break-even rule: switching is cheaper only while history H < N × (Ps − Pc) / (Pc − 0.1 × Ps); for Opus 5 ($5/M) vs Haiku 4.5 ($1/M) that ratio is 8, so a 200-token turn needs under 1,600 tokens of history, which a system prompt plus tool schemas already exceeds.
- Output savings can recover the switch penalty: in the example the cheap model must emit about 1,450+ output tokens to break even, so switch for long file writes or big diffs, not for tool calls and control-flow turns.
- Put model switches on points where the cache is invalid anyway (right after compaction or a context reset), where the switch is free; per-prompt routers measure the next prompt, but cost accrues over the growing prefix.
- Short, independent prompts are where per-prompt routing really works; results from those benchmarks don't carry over to long sessions.
- Claude prompt structure: role, task with "so that" success criteria, context in XML tags (long documents first, question last), 3-5 examples, explicit thinking tags, constraints ("if you are about to break a rule, stop and tell me"), exact output format, and response prefill via the API.

## Links

- [Alook (GitHub)](https://github.com/alookai/alook) — Apache-2.0 multi-agent collaboration platform where people and local coding agents (Claude Code, Codex, Cursor, OpenCode and others) share rooms, channels and DMs with a persistent identity and memory per agent; started with `npx @alook/app onboard` on Node.js 22.12+, with the agent staying on your machine and connecting over WebSocket. The newsletter shows it as an org chart (CEO, PM, engineer, ops agents) coordinating without a human relaying messages.
- [Prompt caching in LLMs](https://www.dailydoseofds.com/p/prompt-caching-in-llms/) — Caching stores the KV tensors of a static prefix (system prompt, tool definitions, project context); the match is on the exact token sequence from the start, so any change or reordering misses. Reads cost 0.1x base input, writes 1.25x, one-hour caching 2x, and caches are model-specific.
- [KV caching in LLMs, explained visually](https://www.dailydoseofds.com/p/kv-caching-in-llms-explained-visually/) — Keeping earlier tokens' key and value vectors means each step computes only the newest token; a demo runs in about 9 s vs 40 s without caching, at the cost of memory (about 10.5 GB for a 4K context on Llama3-70B).
- [LLMOps crash course, part 1](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — Introduces AI engineering and LLMOps, the application/model/infrastructure stack and LLM basics and limits; the full inference-stack material (prefill, decode, batching) is for paying members. (not read: paywall)
- [72 techniques to optimize LLMs in production](https://www.dailydoseofds.com/p/72-techniques-to-optimize-llms-in-production/) — Groups inference optimisations into nine families (compression, attention/architecture, decoding, KV cache management, batching and scheduling, parallelism and kernels, application caching, input/output shaping, routing and cost) by whether they cut prefill compute, decode bandwidth or serving overhead.
- [Anatomy of the .claude folder](https://www.dailydoseofds.com/p/anatomy-of-the-claude-folder/) — Walks through CLAUDE.md, custom commands, skills, subagents and settings.json allow/deny permissions, with personal overrides in gitignored local files; advises keeping CLAUDE.md under about 200 lines of commands, decisions and gotchas, splitting extra rules into files and starting with `/init`.

## Packages and tools

- [Alook](https://github.com/alookai/alook) — Self-hosted platform that gives local coding agents roles, identities and shared channels so they coordinate like a team · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, usable as an Alook agent · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent, the fully open option for Alook · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent CLI, also supported by Alook · area: ai-llm

## Worth learning next

- Measure cache hit rate and cost per session (not per call) in your LLM gateway before adding a model router.
- Context compaction strategies for long agent sessions, and aligning model switches with them.
- Prompt structure and prefill patterns when calling Claude from a Node.js backend.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-cheaper-model-does-not-imply-a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a00c4b101967d19)
