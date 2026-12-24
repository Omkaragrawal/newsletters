---
title: "Your Agent Harness Should Repair Itself"
source: "Daily Dose of Data Science"
date: 2026-06-09
topic: ai-engineering
tags: [agent-observability, evals, llm-as-judge, regression-testing, agent-harness]
link: "https://blog.dailydoseofds.com/p/your-agent-harness-should-repair"
gmail_thread: "19ea916b06eccd46"
---

## Summary

Agent observability tools show what happened in a failed run but not why or how to fix it, so engineers read traces span by span and patch by hand, then repeat with every model upgrade. The issue walks through Opik, an open-source tracing and eval platform, as one closed loop: automatic tracing via a decorator, a built-in coding agent (Ollie) that reads the trace and your source to propose a diff, plain-English test suites run as LLM-as-judge checks, and a sandbox that reruns the whole agent graph. Each fixed failure becomes a regression test, so the harness hardens over time.

## Key takeaways

- Close the loop: trace, diagnose, propose a fix, rerun on the exact failing input, then lock that input in as a regression test; every production failure should grow the test suite.
- Plain-English assertions ("the response must include specific deal details, not just a count") turned into LLM-as-judge pass/fail checks are easier to maintain than numeric metrics on labelled datasets.
- Record which agent configuration (prompt, model, tools) produced each trace, so a failing input can be replayed exactly later.
- Test changes against the whole agent graph, not one LLM call: a prompt playground answers the wrong question when tools and sub-steps interact.
- Keep a human approval gate on automated fixes; the proposed diff changes nothing until approved.

## Links

- [Opik](https://github.com/comet-ml/opik) — Open-source logging, debugging, evaluation and optimisation platform for LLM apps and agents, with tracing for 50+ frameworks, test suites, an agent sandbox and an optimiser; self-hostable with `./opik.sh`. (not read: fetch limit)

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM/agent tracing and eval platform; adds Ollie (trace-to-diff coding agent), plain-English test suites and an agent sandbox. · area: observability
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent graph framework that Opik traces automatically. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework, also supported by Opik's tracing. · area: ai-llm

## Worth learning next

- Add tracing to a small Node.js agent (Opik has a TypeScript SDK) and turn the first real failure into a regression test.
- Study LLM-as-judge reliability: judge prompts, calibration against human labels and judge drift across model versions.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/your-agent-harness-should-repair
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea916b06eccd46)
