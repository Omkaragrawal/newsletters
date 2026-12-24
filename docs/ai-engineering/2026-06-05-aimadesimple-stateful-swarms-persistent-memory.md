---
title: "Stateful Swarms: How Persistent Memory Beats Traditional Agent Architectures"
source: "Artificial Intelligence Made Simple"
date: 2026-06-05
topic: ai-engineering
tags: [multi-agent, agent-memory, context-engineering, long-context, evals, llm-cost]
link: "https://www.artificialintelligencemadesimple.com/p/stateful-swarms-how-persistent-memory"
gmail_thread: "19e96f6d8621c90d"
---

## Summary

Devansh argues that long-context inference and stateless agent loops are the wrong foundation for document-heavy knowledge work, and presents his team's open-source "Stateful Swarms" framework as the alternative. Attention cost grows quadratically, KV-cache traffic through HBM is the real serving bottleneck, and models lose facts in the middle of long inputs, so bigger windows do not fix it; agents that compact their context reread documents and drop findings. Stateful Swarms coordinate specialised worker agents through a persistent, append-only, typed blackboard with provenance on every entry, so a document set is read once and then queried cheaply. On the 1,251-task Harvey Legal Agent Benchmark the authors report 83.74% pooled criteria pass and 17.75% strict all-pass at $1.30 per task, using cheap Gemini Flash models; the piece is also a pitch for the author's company, so treat the numbers as self-reported.

## Key takeaways

- Multi-agent systems lose information when agents hand off natural-language summaries; replacing chat handoffs with a shared, typed blackboard (each entry carrying type, source section, creating worker, iteration, confidence and supports/contradicts links) is the author's answer to single agents beating swarms at equal token budgets.
- The workflow is phased: a planner maps the corpus and target schemas, parallel extractors write source-quoted observations, reviewers synthesise and resolve conflicts, and a supervisor runs a deterministic convergence check that dispatches targeted follow-ups only for remaining gaps.
- Model routing drives the cost: high-volume extraction on Gemini 3.1 Flash Lite ($0.25/$1.50 per M tokens), planning and synthesis on Gemini 3.5 Flash ($1.50/$9.00); reported total $1,626 for 1,251 tasks versus a baseline of about $50.90 per task.
- Provenance makes failures diagnosable: a missed sanctions criterion turned out to be two correctly extracted name variants that were never cross-referenced, a state-processing bug rather than an extraction bug.
- Once state is typed, some updates (confidence propagation, contradiction flags, obligation tracking) can run as plain graph traversals with no LLM call, and new documents only touch the affected subgraph.
- In the author's 10-K test, the swarm produced a 12,657-word memo from seven Datadog filings in 800 s and 2.7M tokens, while a Claude Code sub-agent hit repeated auto-compaction and produced nothing.

## Links

- [Irys Stateful Swarms repository](https://github.com/dl1683/irys-stateful-swarms) — MIT-licensed CLI, benchmark adapter and reasoning traces for the blackboard framework, including the Claude Code session export used in the comparison. (not read: fetch limit)
- [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135) — Dao et al. show the long-context bottleneck is reads and writes between GPU SRAM and HBM, and cut them with tiling; the quadratic cost remains. (not read: fetch limit)
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — Liu et al. find multi-document QA accuracy drops by over 30% when the answer sits in the middle of the context. (not read: fetch limit)
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot) — Chroma's study of 18 frontier models, all of which degrade as input length grows, often abruptly past a threshold. (not read: fetch limit)
- [Introducing Harvey's Legal Agent Benchmark](https://www.harvey.ai/blog/introducing-harveys-legal-agent-benchmark) — Harvey's open long-horizon benchmark for legal agents across practice areas, the yardstick used here. (not read: fetch limit)
- [Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets](https://arxiv.org/abs/2604.02460) — Tran and Kiela argue each inter-agent handoff loses information, so coordination cannot beat a single agent at the same budget; the post claims blackboards escape this. (not read: fetch limit)
- Datadog 10-K investment memo shared by the author is linked only through a tracking redirect. (not read: failed)

## Packages and tools

- [irys-stateful-swarms](https://github.com/dl1683/irys-stateful-swarms) — Open-source blackboard-based multi-agent CLI for long document sets. · area: ai-llm
- [Gemini 3.5 Flash](https://deepmind.google/models/gemini/) — Mid-tier Google model used for planning and synthesis steps. · area: ai-llm

## Worth learning next

- The blackboard pattern from classic AI and how it maps onto an event log or Kafka topic of typed facts with provenance.
- Designing agent state as data (schema, append-only log, graph) instead of prompt text, and how that changes cost per follow-up query.
- Running your own long-context degradation checks before trusting a bigger window.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/stateful-swarms-how-persistent-memory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e96f6d8621c90d)
