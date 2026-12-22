---
title: "AI Agent Engineering Interview #74 - The Greedy Average Trap"
source: "AI Interview Prep"
date: 2026-12-20
topic: ai-engineering
tags: [prompt-optimization, dspy, evals, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-74"
gmail_thread: "1a291d8f01472724"
---

## Summary

An interview-style question about reflective prompt evolution: why is keeping only the prompt with the best average dev-set score and mutating it a bad shortcut, and what limits how diverse the candidate pool can be? The answer is that averaging hides which tasks each prompt solves, so greedy selection throws away specialists and converges early; GEPA keeps a per-task Pareto frontier instead, and its diversity is bounded by the dev set, not a population-size setting.

## Key takeaways

- An average score discards per-task information: a 55% prompt that alone solves the three hardest tasks is deleted by greedy selection in favour of a 70% all-rounder, and what it learned is lost.
- Greedy selection is hill-climbing: every later mutation descends from one prompt, reflection only sees that prompt's failures, and the search stalls in a local optimum that looks like a plateau.
- GEPA keeps every candidate that is best on at least one dev task, drops dominated ones, and picks parents in proportion to the number of tasks they win, so strong prompts get explored more while specialists survive.
- Keeping several lines of descent is what makes system-aware merge useful: it can combine the best module prompt from two different lineages.
- Frontier diversity is limited by dev-set size (about one niche per task), how different the tasks are, eval noise (a "specialist" may be a lucky non-deterministic run, so repeat trials) and a single seed prompt that everything descends from.

## Links

- [AI Agent Engineering Interview #74 - The Greedy Average Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-74) — The post itself, with no outbound links: greedy vs Pareto-frontier selection in GEPA-style prompt evolution and what bounds candidate diversity.

## Packages and tools

- [DSPy](https://github.com/stanfordnlp/dspy) — Framework for programming and optimizing LLM prompts; GEPA is one of its reflective prompt optimizers. · area: ai-llm

## Worth learning next

- Pareto-frontier (multi-objective) selection, and how to design a varied eval set so each case is its own niche.
- Repeated-trial evals for non-deterministic LLM calls before trusting a per-task "win".

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-74
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a291d8f01472724)
