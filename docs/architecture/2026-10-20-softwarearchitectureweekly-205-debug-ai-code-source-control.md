---
title: "How to debug in the age of AI, How to build a Software Factory, Redesigning Source Control at Anthropic and more"
source: "Architecture Weekly"
date: 2026-10-20
topic: architecture
tags: [debugging, case-study, postgres, garbage-collection, llm-observability, digest]
link: "https://softwarearchitectureweekly.substack.com/p/how-to-debug-in-the-age-of-ai-how"
---

## Summary

Issue #205 of Architecture Weekly, a curated list of architecture reading with a short commentary on each link. The highlights are a detective-style piece on debugging three problems in AI-written (but human-designed) features, and Anthropic's redesign of source control (Scion), built on the idea that coding agents, unlike git's original clients, are always online. Follow-up links cover evaluation-based SLOs for agent hallucinations in Grafana, PostgreSQL query-plan rewriting, Uber's sub-millisecond translation service, and a critical look at the "Jev" decision model hype.

## Key takeaways

- Debugging code you did not write yourself (including AI-generated code) is becoming a core skill; the featured piece is recommended as a must-read on how to do it.
- Git assumes offline, decentralized clients; with always-online agents producing very large daily change volumes, flipping that assumption allowed Anthropic to redesign source control, drawing on lessons from Google and Meta.
- Observability for AI agents is expanding from latency and cost to correctness: evaluations check whether answers are correct, complete and polite.
- Query planners rewrite queries (constant folding, subquery and join pushdown); the internals differ between databases, so learn PostgreSQL's specifically.
- Uber hit a P99 under 1 ms for translations by serving everything from memory, and found that creating four heap objects per key-value pair caused heavy Go GC load, so data-structure layout matters at that latency.
- A model claiming it "cannot hallucinate" still is not always correct; treat such claims with skepticism.

## Worth learning next

- Reading PostgreSQL EXPLAIN output and understanding planner rewrites
- Reducing allocations and GC pressure in hot in-memory lookups (Node.js Maps vs objects, V8 GC)
