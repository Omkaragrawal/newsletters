---
title: "AI Agent Engineering Interview #22 - The Synthetic Bug Trap"
source: "AI Interview Prep"
date: 2026-10-11
topic: ai-engineering
tags: [reinforcement-learning, coding-agents, synthetic-data, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-22"
gmail_thread: "1a12a40a5ac15ed8"
---

## Summary

An interview scenario: you need 50,000 runnable environments to RL-train a repo-level bug-fixing agent; real PRs give 3,000 and injected bugs give unlimited. The catch is not "low quality" but a sim-to-real gap: mutated bugs carry a generator fingerprint the agent learns to exploit, so real PRs must calibrate the generator and serve as the evaluation anchor.

## Key takeaways

- Mutation pipelines (take a passing repo, flip a condition or delete a guard, use the newly failing test as reward) are cheap, scalable and verifiable, but full of tells.
- Tells: one-line, one-file bugs one hop from a failing test; issue text generated from the diff that leaks location or fix; bugs only where tests exist, never in under-tested code; and shortcut learning ("find the odd line and revert it").
- Symptom: synthetic reward climbs while the real-PR resolve rate stays flat.
- Use real PRs as anchor and held-out eval, and to calibrate the generator (files touched, bug categories, diff size).
- Write issues from observed behaviour, never from the diff; stack mutations across files; drop tasks the model always or never solves (zero signal under group-based RL).
- Validate each environment with fail-to-pass and pass-to-pass tests so a fix that breaks something else earns nothing; track the sim-to-real gap to know when more synthetic data stops helping.

## Links

- [AI Agent Engineering Interview #22](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-22) — The post itself; it has no outbound links.

## Worth learning next

- Mutation testing (e.g. Stryker for JavaScript) and what it reveals about test-suite gaps.
- Designing held-out evals that reflect real production failures.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-22
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12a40a5ac15ed8)
