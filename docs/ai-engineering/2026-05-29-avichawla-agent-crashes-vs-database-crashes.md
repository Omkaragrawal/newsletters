---
title: "Why Agent Crashes Are Nothing Like Database Crashes"
source: "Daily Dose of Data Science"
date: 2026-05-29
topic: ai-engineering
tags: [agent-reliability, checkpointing, crash-recovery, agent-memory, google-adk]
link: "https://blog.dailydoseofds.com/p/why-agent-crashes-are-nothing-like"
gmail_thread: "19e74fe17b80a58d"
---

## Summary

A database recovers from a crash deterministically by replaying its write-ahead log; a long-running LLM agent cannot, because re-running the same steps may produce different decisions. The issue (written with Google Cloud) illustrates this "decision drift" with an agent reconciling financial records over five days that reads an ambiguous date one way on day 1 and might read it the other way after a restart. The fix is checkpoint-and-resume of the agent's decisions and reasoning, and the issue shows how Google Cloud's Agent Platform offers it natively through Memory Bank, resumable agents in the ADK and event-triggered ambient agents.

## Key takeaways

- Restarting a crashed agent from scratch is not recovery: LLM non-determinism means a re-run can make a different choice early on (03/04 as March or April) and every later step diverges. Agent recovery is a consistency problem, not a retrieval problem.
- Checkpoint the decisions, not just the progress counter: persist accumulated decisions and the reasoning that led to them, rebuild the exact context window on resume, and let human approval gates pause a run indefinitely without holding compute.
- Doing it yourself means state serialisation across sessions, storage and retrieval, and exact context reconstruction; teams otherwise end up hand-rolling Redis pipelines for it.
- Google's ADK resumable agents save full state on crash, timeout or approval pause; Memory Bank turns history and decisions into persistent, consolidated memories; ambient agents start on incoming data instead of a user prompt.

## Links

- Google Cloud's Agent Platform page is linked only through a Substack redirect. (not read: failed)

## Packages and tools

- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's agent framework; supports resumable agents whose state is saved and restored by Agent Runtime. · area: ai-llm

## Worth learning next

- Durable execution engines (Temporal, AWS Step Functions) and how their event-history replay compares with checkpointing an LLM agent's decisions.
- Making agent steps idempotent and recording tool results so a resumed run does not repeat side effects.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-agent-crashes-are-nothing-like
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e74fe17b80a58d)
