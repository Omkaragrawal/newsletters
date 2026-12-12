---
title: "How to debug in the age of AI, How to build a Software Factory, Redesigning Source Control at Anthropic and more"
source: "Architecture Weekly"
date: 2026-10-20
topic: architecture
tags: [debugging, case-study, postgres, garbage-collection, llm-observability, digest]
link: "https://softwarearchitectureweekly.substack.com/p/how-to-debug-in-the-age-of-ai-how"
gmail_thread: "1a158178fb3e713e"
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

## Links

### Highlights

- [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b) — Cindy Sridharan walks through three production bugs (a latency spike, a memory leak and a timeout) to ask whether engineers still need to understand code that agents wrote, and sketches ways of debugging alongside agents.
- [How to Build a Software Factory and Not Fuck Up. Part 1: Why](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and) — The author's own series opener: AI removes coding as the bottleneck, the hand-off-heavy delivery flow loses value, and engineers move to requirements, system design and production debugging.
- [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control) — Anthropic explains why it built Scion, an in-house version control system for a huge monorepo with very high merge rates. Because its clients (mostly agents) are always online, it can split work unevenly between client and server, scale the server horizontally and make commits cheap.

### Follow-up

- [What if your agent's hallucinations had a budget? How to start using SLOs for agent behavior](https://grafana.com/blog/what-if-your-agent-s-hallucinations-had-a-budget-how-to-start-using-slos-for-agent-behavior/) — Grafana proposes treating agent quality like reliability: judges score behaviours such as groundedness as pass or fail, an SLO like 95% over 30 days sets an error budget, and burn alerts catch slow quality drift.
- [Query plan rewriting in PostgreSQL](https://theconsensus.dev/p/2026/09/13/query-plan-rewriting-in-postgresql.html) — A tour of what the Postgres planner does before execution: constant folding, flattening subqueries, pushing filters down, choosing nested loop, merge or hash joins, and handling IN and EXISTS.
- [Translations at Scale: Memory Optimization Techniques That Kept Uber's P99 Under 1ms](https://www.uber.com/us/en/blog/translations-at-scale/) — Uber's translation service spent over 20% of CPU on garbage collection caused by object creation; swapping Go's sync.Map for a value-based map saved about 30% CPU, and a hybrid memory and disk store keyed by integers cut memory use by over 90% while keeping P99 under 1 ms.
- [The rise and fall of Jev hype](https://blog.alexewerlof.com/p/rise-and-fall-of-jev-eval-hype-vs-llm) — Alex Ewerlöf argues that Jev is a general-purpose classifier without reasoning, and uses its hype cycle to show how small the steps since ChatGPT really are.

## Packages and tools

- [Grafana](https://grafana.com/) — Observability platform; the post shows Grafana Assistant creating agent evaluations and suggesting SLO targets. · area: observability
- [PostgreSQL](https://www.postgresql.org/) — Relational database whose query planner rewrites queries before running them. · area: databases-orms
- [Go](https://go.dev/) — Language behind Uber's translation service, where map choice drove GC cost. · area: runtime
- [Git](https://git-scm.com/) — Distributed version control whose offline-client assumption Anthropic's Scion drops. · area: devops-infra
- [Cursor](https://cursor.com/) — AI code editor named in the software factory piece. · area: ai-llm
- [Windsurf](https://windsurf.com/) — AI code editor named in the software factory piece. · area: ai-llm
- [Jev](https://typesafe.ai/blog/jev-1-14) — TypeSafe AI's decision model, the subject of the hype-cycle essay. · area: ai-llm

## Worth learning next

- Reading PostgreSQL EXPLAIN output and understanding planner rewrites
- Reducing allocations and GC pressure in hot in-memory lookups (Node.js Maps vs objects, V8 GC)

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/how-to-debug-in-the-age-of-ai-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a158178fb3e713e)
