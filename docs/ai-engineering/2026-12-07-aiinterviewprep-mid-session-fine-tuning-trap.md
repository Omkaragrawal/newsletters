---
title: "AI Agent Engineering Interview #64 - The Mid-Session Fine-Tuning Trap"
source: "AI Interview Prep"
date: 2026-12-07
topic: ai-engineering
tags: [agents, agent-memory, fine-tuning, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-64"
---

## Summary

An interview-style question on where a user's mid-session correction to an agent should live: the context window, a persistent memory file, the harness/system prompt, or model weights. The answer is a "ladder": keep lessons in the fastest, narrowest layer that works and promote them to slower, wider layers only with evidence.

## Key takeaways

- Fine-tuning on one user's correction is wrong: slow, risks forgetting, affects every user and is hard to undo.
- Layers map to human memory: context = working memory (instant, gone after session), memory file = notebook (persists, editable, deletable), weights = genes (slow, global, nearly irreversible).
- Ladder: context for one-offs; memory file when it recurs or the user says "always" (scoped per user, with provenance, auditable and reversible); harness/system prompt when many users hit it (ship behind evals); weights only for stable population-level patterns, with a regression suite.
- Use an explicit promotion policy (recurrence, scope, verified outcomes) and think in blast radius: one turn, one user, or everyone.
- Memory itself needs different update speeds: identity facts change rarely, feedback preferences update often and decay; one flat file turns into noise.

## Worth learning next

- Designing a scoped, auditable per-user memory store for an LLM feature.
- Prompt and harness changes gated by eval suites in CI.
