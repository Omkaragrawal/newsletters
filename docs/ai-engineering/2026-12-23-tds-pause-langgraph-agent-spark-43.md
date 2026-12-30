---
title: "TDS Daily: Spark 4.3 sparks joy (plus: pause your agent for human approval)"
source: "Towards Data Science"
date: 2026-12-23
topic: ai-engineering
tags: [langgraph, human-in-the-loop, agents, spark, forecasting]
link: ""
gmail_thread: "1a29ffc2f7e1afc6"
---

## Summary

A Towards Data Science daily digest with five new pieces. The agent-engineering items are the most relevant: pausing a LangGraph agent for human approval and resuming it after the process shuts down, treating the software lifecycle as a loop that agents both build and live inside, and a project write-up on why an AI agent's first fix for a data pipeline failed its test. The rest covers five Spark 4.3 features and a comparison of forecast reconciliation methods.

## Key takeaways

- A human-approval step in an agent only works in production if the agent's state is checkpointed to durable storage: pausing must survive a process restart, so the run resumes from the saved checkpoint instead of starting over.
- When agents both write software and become part of it, the SDLC stops being a line (build, test, ship) and becomes a loop of observing, evaluating and changing the agent in production.
- An agent's first proposed fix failing its test is the expected case, not a failure of the approach: tests are the signal that lets an agent loop iterate toward a correct change.
- Spark 4.3 adds practical features such as ASOF JOIN (match each row to the nearest earlier timestamp) and reading ZIP files directly.
- In hierarchical forecast reconciliation, the weighting scheme decides whether OLS or bottom-up wins, so compare methods on your own hierarchy rather than picking one by default.

## Links

- [5 Spark 4.3 Features You Can Use Now, From ASOF JOIN to ZIP Reads](https://towardsdatascience.com/5-spark-43-features-you-can-use-now-from-asof-join-to-zip-reads/) — Thomas Reid walks through five new Spark 4.3 features ready to use today, including time-aligned ASOF joins and reading ZIP archives. (not read: from issue text)
- [How to Pause a LangGraph Agent for Human Approval and Resume It After a Shutdown](https://towardsdatascience.com/how-to-pause-a-langgraph-agent-for-human-approval-and-resume-it-after-a-shutdown/) — Ibrahim Salami shows how to interrupt a LangGraph agent at an approval step and pick it up again even after the process has stopped. (not read: from issue text)
- [Turn the SDLC Into a Loop for Agents That Build and Become Software](https://towardsdatascience.com/turn-the-sdlc-into-a-loop-for-agents-that-build-and-become-software/) — Barr Moses argues the software lifecycle has to become a continuous loop now that agents both write code and are the product. (not read: from issue text)
- [OLS vs. Bottom-Up Forecast Reconciliation: Weights Decide Who Wins](https://towardsdatascience.com/ols-vs-bottom-up-forecast-reconciliation-weights-decide-who-wins/) — Robert Kübler compares two ways of making hierarchical forecasts add up and shows the weights decide which performs better. (not read: from issue text)
- [Why an AI Agent's First Fix Failed Its Test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — Benjamin Nweke's project on an agent that debugs data pipelines, and what its first failed fix revealed. (not read: from issue text)

## Packages and tools

- [LangGraph](https://www.langchain.com/langgraph) — Framework for stateful, graph-based LLM agents with checkpointing and human-in-the-loop interrupts. · area: ai-llm
- [Apache Spark](https://spark.apache.org/) — Distributed data processing engine; version 4.3 adds ASOF JOIN and ZIP reads. · area: databases-orms

## Worth learning next

- Durable execution for agents: checkpoint stores (Postgres, Redis) behind LangGraph or a workflow engine, and how a Node.js service would resume a paused run.
- Designing approval gates for agent actions that touch money or user data, a direct fit for fintech backends.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29ffc2f7e1afc6)
