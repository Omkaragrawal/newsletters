---
title: "AI Agent Engineering Interview #39 - The Zero-Gradient Trap"
source: "AI Interview Prep"
date: 2026-11-10
topic: ai-engineering
tags: [ai-agents, interview-prep, prompt-optimization, evals]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-39-1ed"
---

## Summary
This interview prompt asks how to optimize an agent's harness (prompts, tools, memory and workflow code) when there is no gradient to follow. The weak answer is asking a stronger model to rewrite the prompt and keeping whichever scores higher, which amounts to a random walk. The suggested answer treats the optimizer LLM's context as the gradient: feed it the real harness, score history, failure traces, per-task breakdowns and invariants, and run a population-based search instead of hill-climbing.

## Key takeaways
- Without signal, an LLM produces plausible rewrites, not improvements; it polishes wording while the same failure persists.
- Give the optimizer the harness verbatim, past candidates with scores, and especially execution traces showing where runs failed.
- Per-task results matter because an average can hide gains on hard tasks and losses on easy ones.
- State invariants explicitly so fixes for today's failures do not break earlier wins.
- Keep an archive of good harnesses, mutate or merge parents, and keep any candidate that wins on some task subset (a Pareto frontier).
- Smoke-test each candidate cheaply first, since most mutations break the harness; DSPy's GEPA optimizer implements this approach.

## Worth learning next
- Log structured traces of your own LLM feature runs so failures can be analysed and fed back into prompt changes.
- Try DSPy optimizers on a small task to see trace-driven prompt optimization in practice.
