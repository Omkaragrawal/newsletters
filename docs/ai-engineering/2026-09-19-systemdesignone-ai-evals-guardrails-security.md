---
title: "AI Evals, Guardrails & Security - A Deep Dive"
source: "System Design One"
date: 2026-09-19
topic: ai-engineering
tags: [llm-evals, guardrails, llm-as-judge, golden-test-set, ai-security]
link: "https://newsletter.systemdesign.one/p/llm-evaluation-and-guardrails"
gmail_thread: "1a0b97bdf95608aa"
---

## Summary

Part 6 of the Generative AI Masterclass, written with guest author Louis-François Bouchard, frames the "trust layer" around an AI system: evaluation before deployment, guardrails at runtime, observability in production and security across all three. The free part covers evaluation in depth: why LLM output has no assert statement, a grader hierarchy, golden test sets, offline vs online evaluation, calibrating LLM-as-judge, a per-component metric stack and running evals in CI. It stops at the start of Part 2 (guardrails); the rest is for paid members, so this note is a free preview only.

## Key takeaways

- Use the cheapest grader that catches the failure: deterministic checks (schema parses, tool arguments valid, code runs, latency under cap) first, then rubric or LLM graders for subjective quality, and humans only where stakes are high.
- Build a golden set of 20-50 cases from real failures, grow it to 50-100, split it into in-scope, out-of-scope and adversarial cases, version prompts and data with each case, and keep a hidden holdout so you do not overfit prompts to the suite.
- For LLM-as-judge prefer pass/fail per criterion, have the judge write its critique before the verdict, use pairwise grading for subjective comparisons, and calibrate on 30-50 human-labelled examples before trusting it.
- Counter judge biases: swap answer order (position bias), use a different model family than the one being graded (self-preference) and include length-matched pairs (verbosity bias).
- Grade agents by the end state they leave (refund issued, file written, test passed), not by the path; trajectory metrics such as step count, loops and tokens per task are for diagnosis, not release gates.
- Run evals in CI like unit tests with two suites: a regression suite that should stay near 100% and a capability suite that should stay below 100%; repeat each suite 3-5 times per change because one run's drop can be noise.
- pass^k (all k attempts succeed) matters for unsupervised agents: a 10% failure rate gives about a 57% chance of at least one failure across eight tasks.

## Links

- [AI Evals, Guardrails & Security - A Deep Dive](https://newsletter.systemdesign.one/p/llm-evaluation-and-guardrails) — The post itself; the free part covers the evaluation half of the trust layer and stops at guardrails (not read: from issue text).

## Packages and tools

- [τ-bench](https://github.com/sierra-research/tau-bench) — Sierra's benchmark for customer-service agent tasks that introduced the pass^k reliability metric · area: ai-llm

## Worth learning next

- Add a small golden-set eval suite with repeated runs to the CI pipeline of an LLM feature in a Node.js service.
- Calibrate an LLM-as-judge against human labels and measure agreement before using it as a gate.
- RAG retrieval metrics (hit rate, MRR, context precision and recall, faithfulness) on your own data.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/llm-evaluation-and-guardrails
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b97bdf95608aa)
