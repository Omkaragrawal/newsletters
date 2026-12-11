---
title: "AI Agent Engineering Interview #62 - The Harness Overfitting Trap"
source: "AI Interview Prep"
date: 2026-12-05
topic: ai-engineering
tags: [agents, evals, overfitting, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-62"
---

## Summary

An interview question about an agent whose workflow code tripled after rounds of automated LLM-driven optimisation: it now aces the optimisation set but fails simple tasks it used to handle. The point is that when an LLM rewrites your harness from benchmark failures, the harness is effectively the model and needs regularisation like any trained model. (The email version cuts off partway through the regularisation section.)

## Key takeaways

- Treat the harness as the model and the optimisation tasks as the training set; the classic training failure modes reappear as code.
- Complexity creep: the optimiser patches each failure with a new step, branch, retry or special-case prompt and rarely deletes anything, like fixing every failing test with another if-statement.
- Harness overfitting: gains don't transfer, and the bloated workflow can do worse on new hard tasks too.
- Harness-level forgetting: old capabilities regress because nobody re-tests them.
- "More iterations" makes it worse; regularisation for a harness starts with frozen invariants injected into the optimiser's prompt every round so core steps and capabilities can't move.

## Worth learning next

- Held-out and regression eval sets for agent workflows, run on every prompt or harness change.
- Keeping agent harness code small: measuring complexity and pruning unused branches.
