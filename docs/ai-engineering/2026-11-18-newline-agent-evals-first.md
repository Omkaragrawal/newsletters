---
title: "Your agent said it was done. Was it?"
source: "newline"
date: 2026-11-18
topic: ai-engineering
tags: [ai-agents, evals, llm-as-judge, ci, observability]
link: ""
---

## Summary

Argues that an agent's polite final answer is a weak signal: it can hide retry loops, wasted tokens, rate-limit hits and duplicate side effects. The fix is to write evals before changing agent behaviour, grade the trace (tool calls and state changes) rather than only the answer, and run the suite in CI on every prompt change.

## Key takeaways

- Prompt changes that fix one workflow can silently break another, such as skipping a required audit tool call; the failure is visible only in the trace.
- Start with a small golden dataset for one workflow: input, expected outcome and a way to verify success, ideally taken from real failures.
- Score with deterministic checks first (was the right tool called, is there a booking reference), then LLM-as-a-judge for qualities like tone, phrased as yes/no questions.
- Log trace, latency and token counts per case so failures arrive with evidence; cost and latency spikes flag looping behaviour early.
- Gate CI on pass rate only once scoring is stable; quarantine flaky or ambiguous cases with a note instead of deleting them, to keep the baseline valid.
- Turn production guardrail hits (latency or token budgets exceeded) into new eval cases.

## Worth learning next

- Building a trace-based eval harness for a Node.js agent with OpenTelemetry spans per tool call.
- Idempotency keys on agent tool calls to prevent duplicate side effects.
