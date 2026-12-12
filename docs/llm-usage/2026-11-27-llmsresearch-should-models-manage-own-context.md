---
title: "Should Models Manage Their Own Context?"
source: "LLMs Research"
date: 2026-11-27
topic: llm-usage
tags: [context-engineering, prompt-caching, compaction, coding-agents, token-costs]
link: "https://llmsresearch.substack.com/p/should-models-manage-their-own-context"
gmail_thread: "1a21cfd6985a0b0f"
---

## Summary

Weighs two opposing views on agent context: keep the whole trajectory because long-context KV caches have become cheap, or keep live context small and let the model decide what stays. It reviews recent papers (model-editable context files, short-context compaction studies, self-managed context across frontier models, trained compaction notes) and then does the cost math, showing that prompt-cache economics, not raw token counts, decide what long context really costs and when edits pay back.

## Key takeaways

- Current harnesses compact bluntly (auto-compaction near the window limit, clearing old tool results past a threshold); early instructions can be lost.
- Self-managed context reached roughly equal accuracy at substantially lower compute or cost when the model is good at cutting; some smaller models never compact at all, and a bigger window can make agents hoard context and cost more without better answers.
- Short context only works if the model writes concisely; verbose trajectories collapsed at small budgets. Selective reading with grep/sed beat stuffing whole inputs.
- With a warm cache, a step on a 200K context is ~14-25x cheaper than uncached; shrinking cached context 10x only cuts the step ~2-2.5x because new tokens and output don't shrink.
- Cache hits need an exact prefix: a small edit near the top re-writes everything after it and may need hundreds of steps to pay back, while a large compaction pays back in a handful of steps. Rule: payback steps ≈ (tokens rewritten / tokens removed) x (cache-write price / cache-hit price).
- Naive trimming ("keep last N tool results") can cost more than never trimming because each trim breaks the cache.
- Risks of cutting: agents degrade by step count, fixed compaction budgets eventually lose needed facts, and editable context can persist injected instructions.
- Practical advice: check cache discount and TTL before compacting, cut big and rarely, keep raw history searchable (compaction as a view, not a delete), and judge by task success after the cut.

## Links

- [Context Language Models](https://arxiv.org/abs/2609.37725) — Proposes letting a language model keep its working context in a file it can freely edit (delete stale output, rewrite plans, replace long results with notes), and reports an 11.4% relative accuracy gain at about 21.5% less compute on BrowseComp-Plus over leading context-management methods.
- [You don't need long context](https://arxiv.org/abs/2611.05306) — Argues that frequent compaction keeps accuracy almost intact at short context lengths, even on long-horizon software engineering tasks, questions the need for long-context models, and proposes semantic state space models that carry a short readable state between fresh contexts.
- [CTXAgent - Self-Controlled Context Management of LLM Agents](https://arxiv.org/abs/2610.34425) — An agent harness where the model decides when to compact, what to keep and what hand-off notes to write using two tools and a short instruction; across seven frontier models most strong ones manage context well, and with Claude Opus 5.5 it matches Claude Code's success at 34% lower cost than the explicit 200K setting.
- [MEMENTO: Learning Context Management for Long Context Processing Agents](https://arxiv.org/abs/2611.00244) — Trains Qwen3-8B, first with fine-tuning on synthetic trajectories and then with RL, to compact its history into self-written notes; on book-level QA with books up to 2.5M tokens accuracy rises from 36.9% to 67.8% while never holding more than 20K tokens.
- [Cache Engineering for Agents](https://arxiv.org/abs/2610.28577) — Introduces the AKV serving engine, which lets agents drop KV cache entries and re-position the remaining ones instead of rewriting the prompt; a rolling drop of old tool responses beats threshold-triggered summarization by 1.7 points at 27.7% lower cost and up to 1.2x throughput.
- [How Fast Do Agents Rot? An Empirical Study of Long-Horizon Degradation in LLM Agents for Production Decision-Making](https://arxiv.org/abs/2609.01660) — Finds that agent success decays geometrically with the number of steps because per-step reliability stays below 1 even for the best models, and that step count rather than context length drives the decay.
- [Don't Just Trust Your Memory: Evidence-Linked Memory Reduces Memory-Induced Degradation in LLM Agents](https://arxiv.org/abs/2611.14320) — Presents WikiTrace, an agent memory that links each stored lesson to a summary and the raw trajectory it came from so the agent can verify it; it beats other memory systems on five agentic benchmarks and reduces drops caused by bad memories.
- [Periodic Weak Spots: Phase Sensitivity from Chunked KV-Cache Compression](https://arxiv.org/abs/2609.36322) — Shows that models with chunked KV-cache compression retrieve information unevenly depending on where a token falls relative to compression-window boundaries, with accuracy swinging by up to 40 points in large open-weight models.

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's agentic coding CLI; auto-compacts near the window limit, and in CTXAgent's tests with Opus 5.5 it never compacted and hoarded up to 688K tokens with the 1M window. · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — OpenAI's coding agent; calls a compaction endpoint once a token limit is crossed, and Codex-style summarization is the strongest baseline CLM beats. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine NVIDIA used on H100s to measure how decode cost per token grows with context length. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework; CLM's Suffix Cache Reuse matches standard SGLang with 35% less prefix compute. · area: ai-llm
- [Letta (MemGPT)](https://github.com/letta-ai/letta) — Framework for stateful agents that grew out of MemGPT, the 2023 idea of paging content in and out of the context window like RAM. · area: ai-llm

## Worth learning next

- Prompt caching mechanics and TTLs in the Claude/OpenAI APIs, and structuring Node.js agent loops to preserve cache prefixes.
- Context editing and compaction settings in coding agents, and measuring their cost per task.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/should-models-manage-their-own-context
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21cfd6985a0b0f)
