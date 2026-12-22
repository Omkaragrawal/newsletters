---
title: "What It Takes to Build a Production Agent Harness"
source: "Daily Dose of Data Science"
date: 2026-09-15
topic: ai-engineering
tags: [agent-harness, agent-observability, agent-evals, agent-memory, langgraph]
link: "https://blog.dailydoseofds.com/p/what-it-takes-to-build-a-production"
gmail_thread: "1a0a17bcb4000633"
---

## Summary

The issue announces Part 1 of a series on building an agent harness with LangChain and LangGraph, listing the design questions a harness must answer (run versus persistent state, tool-error propagation, deterministic versus model-driven transitions, resuming interrupted runs). The main piece then shows two feedback paths for improving an agent without changing model weights: Hermes Agent saving successful procedures as skills, and Opik turning a failed production trace into a reviewed fix, a rerun and a regression test.

## Key takeaways

- The harness, not the model, decides what happens when a tool fails mid-run: retry, show the error to the model, ask a human or stop; the same goes for message history, permissions and resuming without repeating completed work.
- Agents can improve by changing artifacts around the model (instructions, skills, tool descriptions, retrieval policy, config, eval cases); version them so you can explain and roll back behaviour changes.
- Skills saved after a successful run inherit that run's judgment (brittle or costly methods); evaluate and version automatic skill edits before promoting them.
- A production incident becomes reusable only when you record the first divergent step, whether the fault was model, tool, config or code, the fix, and a test that fails if the behaviour returns: failed trace, diagnosis, diff, human approval, rerun, regression test.
- Trace each agent turn as a root span with child spans for model calls (messages, tokens, cost) and tool calls (arguments, results); the visible error often appears after the real fault.
- LLM-judged natural-language assertions suit behavioural checks, but prefer deterministic validators for schemas, exit codes, database state and exact tool arguments, and require repeated passes for non-deterministic agents.

## Links

- [What It Takes to Build a Production Agent Harness](https://blog.dailydoseofds.com/p/what-it-takes-to-build-a-production) — The issue on the web, with the harness series announcement and the Hermes plus Opik walkthrough including setup commands and a regression suite example. (not read: from issue text)
- [Opik on GitHub](https://github.com/comet-ml/opik) — Apache-2.0 tracing, evaluation and test-suite platform that can run self-hosted. (not read: from issue text)

## Packages and tools

- [LangChain](https://github.com/langchain-ai/langchain) — Model, message and tool interfaces used for Part 1 of the harness series. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Explicit state transitions and execution control for agents. · area: ai-llm
- [Hermes Agent](https://hermes-agent.nousresearch.com/) — Agent that stores learned procedures as skill files and evolves prompts and skills offline with GEPA. · area: ai-llm
- [Opik](https://github.com/comet-ml/opik) — LLM tracing, alerts, test suites with LLM-judged assertions, and an agent playground; self-hostable. · area: observability
- [opik-hermes](https://pypi.org/project/opik-hermes/) — Plugin that records each Hermes turn as a trace with model and tool spans. · area: observability
- [pip-audit](https://github.com/pypa/pip-audit) — Python dependency vulnerability scanner used in the failing-run example. · area: security

## Worth learning next

- Checkpointing and resumable execution for agent runs (LangGraph persistence, durable workflows)
- OpenTelemetry-style tracing for LLM and tool calls in a Node.js agent
- Turning production incidents into regression eval cases in CI

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/what-it-takes-to-build-a-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a17bcb4000633)
