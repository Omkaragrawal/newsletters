---
title: "AI Agent Engineering Interview #12 - The Execution Benchmark Trap"
source: "AI Interview Prep"
date: 2026-10-01
topic: ai-engineering
tags: [evals, coding-agents, benchmarks, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-12"
gmail_thread: "1a0f662fb39d2383"
---

## Summary

An interview-style question: a stronger coding model scores lower than last quarter's model on the same Docker-based, execution-graded benchmark. The post argues that an execution benchmark is itself software with dependencies that rot, so you audit the benchmark before declaring a model regression, and lists the five usual culprits.

## Key takeaways

- First run the gold (reference) patches through today's container: if the known-good solution fails, the benchmark is broken, not the model.
- Sort every failure into infra error, timeout, patch did not apply, or assertion failed; only validated assertion failures say anything about the model.
- Unpinned dependencies in a rebuilt image (environment drift), over-specified hidden tests (false negatives) and loose tests that inflated last quarter's baseline (false positives) all fake a regression.
- On agentic benchmarks check the patch-apply rate: a model trained on a different edit format can write correct fixes that never land.
- With a few hundred tasks at pass@1, a 2-point drop can be noise; re-run with several seeds and report confidence intervals.

## Worth learning next

- Pinning and validating Docker images for CI test environments
- Reporting eval results with confidence intervals

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-12
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f662fb39d2383)
