---
title: "AI Agent Engineering Interview #39 - The Zero-Gradient Trap"
source: "AI Interview Prep"
date: 2026-11-10
topic: ai-engineering
tags: [ai-agents, interview-prep, prompt-optimization, evals]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-39-1ed"
gmail_thread: "1a1c251d77476845"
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

## Links

- [AI Agent Engineering Interview #39 - The Zero-Gradient Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-39-1ed) — The post itself, read from the email. It explains how to optimize an agent harness without gradients by putting the harness code, scored past candidates, failure traces, per-task results and invariants into the optimizer LLM's context, then running a population search with a Pareto frontier and cheap smoke tests. It mentions OPRO (2023) and DSPy's GEPA by name but links neither.

## Packages and tools

- [DSPy](https://github.com/stanfordnlp/dspy) — Stanford framework for programming and optimizing LLM pipelines; the issue points to its GEPA optimizer, which mutates prompts by reflecting on execution traces and keeps a Pareto set of candidates. · area: ai-llm

## Worth learning next
- Log structured traces of your own LLM feature runs so failures can be analysed and fed back into prompt changes.
- Try DSPy optimizers on a small task to see trace-driven prompt optimization in practice.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-39-1ed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c251d77476845)
