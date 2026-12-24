---
title: "A Case Study in AI Product Development"
source: "Refactoring"
date: 2026-07-29
topic: engineering-career
tags: [ai-native-teams, agent-harness, product-development, case-study, code-review]
link: "https://refactoring.fm/p/a-case-study-in-ai-product-development"
gmail_thread: "19faccb35104bef8"
---

## Summary

Luca Rossi walks through how TRM Labs rebuilt its product development process after AI made coding cheap, and encoded the new process in an internal harness called Cortex that the team is open-sourcing. The core argument is that AI coding tools speed up the inner loop (describe a feature, get working code), while the outer loop (deciding what to build, shaping and reviewing it, releasing, learning from production) stays slow, so bottlenecks simply move to reviews, product shaping and customer signal. TRM replaced a nine-stage, role-based handoff process with six outcomes in three groups. The free part stops before the sections on Cortex itself (reviewable artifacts, deterministic gates, repository context), the rollout from a greenfield project to a regulated system, and keeping human judgment in the loop; those are paywalled.

## Key takeaways

- Measure end-to-end throughput, not engineering speed: when agents write code faster, the constraint moves to PR review, deciding what "good" looks like, and getting customer signal, and shipping the wrong thing faster is still waste.
- TRM's old process had nine stages organised around roles (Product Owner writes the spec, Technical PM translates it, Technical Anchor implements); the new one has six outcomes in three groups: Sense and Decide, Shape and Make, Communicate and Learn.
- Artifacts such as specs, plans and decision records matter more when agents implement, because they trace execution and keep history, but no single role has to own each one any more.
- PMs and EMs can now prototype and test feasibility; engineers can pull customer context and draft specs themselves.
- Specialists (design, security) get more leverage by turning their judgment into platforms: design systems, components, security policies and workflows that guide everyone else.

## Links

- [Acceleration whiplash](https://refactoring.fm/p/acceleration-whiplash) — Luca's earlier piece on the gap between how fast AI lets you start work and how slowly review and decision-making scale; linked twice in the issue. (not read: fetch limit)
- [TRM Labs](https://www.trmlabs.com/) — The company in the case study: it builds blockchain and AI investigation tools that help law enforcement, regulators and financial institutions trace illicit activity, plus crypto compliance products.
- [Product engineering at TRM: five principles](https://www.trmlabs.com/trm-tech-blog/product-engineering-at-trm-five-principles-that-guide-why-what-and-how-we-build) — TRM's own engineering blog post on the principles behind how it decides what to build; found by search, not linked in the issue. (not read: fetch limit)

## Packages and tools

- [Cortex (TRM Labs)](https://www.trmlabs.com/) — TRM's internal harness that encodes its product workflow (reviewable artifacts, deterministic gates, repository context); being open-sourced. · area: ai-llm

## Worth learning next

- Designing deterministic gates (tests, linters, policy checks) around coding agents so review load does not grow with agent output.
- Writing specs and decision records (ADRs) that both humans and agents can work from.

## Source

- Issue on the web: https://refactoring.fm/p/a-case-study-in-ai-product-development
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19faccb35104bef8)
