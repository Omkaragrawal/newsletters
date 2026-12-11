---
title: "Should Models Manage Their Own Context?"
source: "LLMs Research"
date: 2026-11-27
topic: llm-usage
tags: [context-engineering, prompt-caching, compaction, coding-agents, token-costs]
link: "https://llmsresearch.substack.com/p/should-models-manage-their-own-context"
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

## Worth learning next

- Prompt caching mechanics and TTLs in the Claude/OpenAI APIs, and structuring Node.js agent loops to preserve cache prefixes.
- Context editing and compaction settings in coding agents, and measuring their cost per task.
