---
title: "The Sequence AI of the Week #895: OpenAI's Show Us Where Coding Evals Break"
source: "TheSequence"
date: 2026-07-15
topic: ai-engineering
tags: [swe-bench, benchmarks, evals, coding-agents]
link: "https://thesequence.substack.com/p/the-sequence-ai-of-the-week-895-openais"
gmail_thread: "19f658212467173f"
---

## Summary

TheSequence walks through OpenAI's audit of the SWE-Bench Pro coding benchmark. The free part sets out the core point: a score reported to one decimal place can still be invalid if the benchmark rejects correct fixes, accepts incomplete ones, or tests behaviour the task prompt never asked for. OpenAI found that close to a third of the public split is defective and withdrew its earlier advice that the field adopt the benchmark. The rest of the visual explainer is for paid subscribers.

## Key takeaways

- Precision is not validity: OpenAI estimates about 30% of SWE-Bench Pro's 731 public tasks are broken (its agent-assisted audit flagged 200 tasks, 27.4%; a parallel review by experienced engineers flagged 249, 34.1%).
- Frontier scores on the benchmark rose from 23.3% to 80.3% in eight months, so part of that curve measures test defects, not coding skill. Treat a leaderboard jump as a question about the test before crediting the model.
- Coding benchmarks are meant to be executable specifications; when hidden tests demand behaviour the prompt doesn't state, they grade guessing rather than engineering.
- Coding agents can help audit the benchmarks that grade them: agent-assisted review found roughly the same defect rate as human engineers.

## Links

- [Separating signal from noise in coding evaluations (OpenAI)](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) — OpenAI's audit of SWE-Bench Pro: defect categories, the agent-assisted and human audit numbers, and why it no longer recommends the benchmark as-is. (not read: fetch limit)

## Worth learning next

- How to build an internal eval set for your own codebase (tasks with clear specs and tests that accept any correct fix).
- Failure modes of test-based grading: over-specified tests, under-specified prompts, flaky environments.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-ai-of-the-week-895-openais
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f658212467173f)
