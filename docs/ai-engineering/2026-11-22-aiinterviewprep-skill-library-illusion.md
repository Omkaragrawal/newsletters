---
title: "AI Agent Engineering Interview #50 - The Skill Library Illusion"
source: "AI Interview Prep"
date: 2026-11-22
topic: ai-engineering
tags: [agents, agent-memory, retrieval, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-50"
---

## Summary

An interview-style breakdown of why an agent's growing skill/experience library can lower success rates. Rather than raising top-k or swapping embedding models, it treats agent memory as a cache that needs an eviction policy and lays out how to diagnose and manage its lifecycle.

## Key takeaways

- Diagnose with a top-k sweep (k = 1, 3, 5, 10) on replayed tasks: success peaking at small k means distraction; the right skill never appearing means retrieval; contradictory or stale results mean lifecycle.
- Append-only libraries rot through near-duplicates, stale skills, poisoned writes (judge marked a failure as success) and distractors.
- Gate writes: retrieve similar entries first and choose ADD, UPDATE, DELETE or NOOP (Mem0-style).
- Track per-skill utility (retrieved, used, success rate) and evict low-utility entries LFU-style.
- Consolidate near-duplicates into one general skill with site-specific implementations; filter by metadata before embedding search with small k.
- Regression-test the library by replaying held-out tasks with skills on vs. off.

## Worth learning next

- Agent memory designs (Mem0, ReasoningBank) and how they map to cache eviction policies.
- Building replay-based eval harnesses for agents in a Node.js/TypeScript service.
