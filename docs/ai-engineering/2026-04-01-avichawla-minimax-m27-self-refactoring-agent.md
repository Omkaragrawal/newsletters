---
title: "MiniMax M2.7: The self-refactoring Agent architecture"
source: "Daily Dose of Data Science"
date: 2026-04-01
topic: ai-engineering
tags: [agent-harness, agents, agent-memory, self-improvement, agent-evals]
link: "https://blog.dailydoseofds.com/p/minimax-m27-the-self-refactoring"
gmail_thread: "19d45be49966249a"
---

## Summary

Explains how MiniMax's M2.7 improves by rewriting its own agent harness (skills, memory, workflow rules, tools) instead of its weights. The model runs a task, analyses failures, plans and applies scaffold changes, scores them on a benchmark, keeps or reverts them, and writes self-criticism into memory for the next round. Over 100+ internal rounds it found optimisations nobody asked for and gained about 30% on internal evals without retraining. On 22 competitions from OpenAI's MLE Bench Lite it reached a 66.6% average medal rate.

## Key takeaways

- Improvement without retraining: the weights stay fixed while the harness evolves, so the loop can in principle run continuously in production.
- The self-optimisation cycle is run, analyse failures, edit scaffold, evaluate against a benchmark, keep or revert, and record lessons in memory; the keep-or-revert gate against a benchmark is what makes it safe to automate.
- Changes it discovered on its own: a search over sampling parameters (temperature, frequency and presence penalties), workflow rules like checking other files for the same bug after a fix, and loop detection to escape repeated failures.
- MLE Bench Lite (22 competitions, one A30 GPU each) with short-term memory, self-feedback and self-optimisation: best run 9 gold, 5 silver, 1 bronze; 66.6% average medal rate, tied with Gemini 3.1, behind Opus 4.6 (75.7%) and GPT-5.4 (71.2%).
- Broader signal: agent performance increasingly depends on the harness, not just the model.

## Links

- [MiniMax M2.7: Early Echoes of Self-Evolution](https://www.minimax.io/blog/minimax-m27) — MiniMax's official post on M2.7's self-optimisation loop and benchmark results. (not read: fetch limit)

## Packages and tools

- [MiniMax M2.7](https://www.minimax.io/blog/minimax-m27) — MiniMax's agentic model that iteratively rewrites its own harness. · area: ai-llm

## Worth learning next

- Build a keep-or-revert loop for your own prompts and agent rules, gated by an eval set.
- Loop detection and step budgets in agent runtimes.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/minimax-m27-the-self-refactoring
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d45be49966249a)
