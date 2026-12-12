---
title: "AI Agent Engineering Interview #25 - The Synthetic Planner Trap"
source: "AI Interview Prep"
date: 2026-10-14
topic: ai-engineering
tags: [interview-prep, ai-agents, fine-tuning, agent-design]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-25"
gmail_thread: "1a13a919e4c95346"
---

## Summary

The question is how to train a dedicated planner model when all you have are raw agent action logs and no written plans. The usual pipeline filters to successful runs, has a teacher LLM split each trajectory into labelled steps, and splits that into a planner dataset (task to steps) and an executor dataset (step plus context to actions). The trap is hindsight leakage: the teacher sees the whole run, so it writes plans that use facts the agent only discovered later, and the trained planner learns to commit to guesses. Filtering to successes also removes every dead end and replan, so the planner never learns to change course.

## Key takeaways

- Training on unfiltered logs imitates failures, but filtering to successes introduces survivorship bias.
- Hindsight leakage happens when labels use information that was not available at decision time, e.g. "buy from Vendor C" before vendors A and B had failed.
- Make labels causal: the labeller should only see the task and observations available at that step.
- Write steps at the level of intent ("compare in-stock configs against the spec"), not the specific outcome.
- Turn every observation that changed course into its own example of state at step t mapped to a revised plan, so the model learns to replan.
- Re-run the executor on generated plans and keep only those that reproduce success.

## Links

- [AI Agent Engineering Interview #25 - The Synthetic Planner Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-25) — The post itself, which cites no outside sources. It walks through filtering, segmenting and splitting agent logs into planner and executor datasets, then explains why a teacher that sees the whole run leaks hindsight into the plans and how causal labelling and replan-point examples fix it.

## Worth learning next

- Read about hindsight relabelling and label leakage in ML datasets, which is the same issue as using future features in training data.
- If you log agent runs from a Node.js backend, record what the agent had observed at each step so causal datasets can be built later.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-25
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13a919e4c95346)
