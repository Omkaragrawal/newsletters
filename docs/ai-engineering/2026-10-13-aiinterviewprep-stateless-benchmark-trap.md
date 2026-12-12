---
title: "AI Agent Engineering Interview #24 - The Stateless Benchmark Trap"
source: "AI Interview Prep"
date: 2026-10-13
topic: ai-engineering
tags: [coding-agents, agent-evals, code-quality, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-24"
gmail_thread: "1a134ad5e5035914"
---

## Summary

An interview scenario: a coding agent scores well on single-issue benchmarks, but after 20 consecutive tasks in one repo the team wants it switched off. The point is that single-issue evals are stateless (each task starts from a clean, human-maintained repo), so they never measure the "codebase entropy" an agent creates when its own output becomes its next input.

## Key takeaways

- In production the agent lives with its earlier changes: duplicate helpers, inconsistent patterns, loosened tests and growing coupling make each later task's context noisier, even though every PR passes on its own.
- Stateful evaluation: chain tasks so task N starts from the agent's output on N-1 and plot success rate against task number; a falling curve means self-inflicted degradation.
- Run pass-to-pass tests across the whole sequence, since a regression from task 4 may surface at task 17.
- Protect test integrity: diff test files and compare mutation scores before and after; a drop means the agent is weakening the safety net.
- Track maintainability trends per task (static-analysis warnings, duplication, complexity, net lines added) and human cost (review time, revert rate, code rewritten within two weeks).
- Headline answer: measure the degradation curve over many fixes, not just pass@1 on isolated issues.

## Links

- [AI Agent Engineering Interview #24 - The Stateless Benchmark Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-24) — The post itself; it has no outbound content links or named tools.

## Worth learning next

- Mutation testing in a Node.js codebase (e.g. Stryker) as a guard on agent-written tests.
- Tracking code-health metrics in CI to spot agent-driven drift.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-24
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a134ad5e5035914)
