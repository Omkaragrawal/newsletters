---
title: "How AI Transformed Database Debugging at Databricks"
source: "ByteByteGo"
date: 2026-01-06
topic: ai-engineering
tags: [agent-platform, databases, debugging, agent-evals, dspy, case-study]
link: "https://blog.bytebytego.com/p/how-ai-transformed-database-debugging"
gmail_thread: "19b94294b3956372"
---

## Summary

ByteByteGo retells how Databricks built an internal agent platform that cut database debugging time by up to 90% across thousands of MySQL OLTP instances in hundreds of regions on three clouds. Before it, on-call engineers hopped between Grafana, internal dashboards, InnoDB status from the CLI and slow-query logs in cloud consoles. The team went through three versions (a scripted SOP checklist, then anomaly detection, then an interactive chat assistant), and only the third stuck. The post covers the foundation they built first (a central-first sharded control plane called Storex, layered access control, unified orchestration), the agent framework, its validation loop and multi-agent specialisation.

## Key takeaways

- Observe on-call engineers before building: the real time sink was gathering context (what changed, what normal looks like, who knows this system), not fixing; tooling fragmentation and unclear "safe mitigation" guidance were the other two pains.
- A static SOP-following agent failed and so did pure anomaly detection; what worked was a conversational assistant that encodes expert debugging steps and answers follow-up questions.
- Build the platform before the agent: a global "central-first, sharded" instance gives one interface while sensitive data stays in its region (8 regulatory domains), and permissions are enforced per team, per resource and per RPC so agents and humans get the same guardrails.
- Decouple prompts from tools: tools are plain Scala classes with typed signatures and a docstring, and the LLM infers input format, output shape and meaning; prompts can be optimised (DSPy and MLflow-style) without touching tool code.
- Regression-test the agent by replaying snapshots of production state (schemas, instance info, CPU/IOPS metrics, expected diagnosis) and scoring answers with a judge LLM on accuracy and helpfulness; store results in tables to track trends.
- Prefer several specialised agents (database internals, client traffic patterns) that collaborate on root cause over one generalist; new engineers could start an investigation in under five minutes.

## Links

- [How We Debug 1000s of Databases with AI at Databricks](https://www.databricks.com/blog/how-we-debug-1000s-databases-ai-databricks) — The original Databricks post: Storex as a global coordinator over regional shards, a DSPy-inspired framework where tools are Scala classes with docstrings, snapshot replay with a judge LLM for validation, and up to 90% less debugging time.
- [Build generative AI apps using DSPy on Databricks](https://docs.databricks.com/aws/en/generative-ai/dspy/) — Databricks docs describing DSPy as a framework for building and tuning agents in code with automatic prompt optimisation, with example notebooks for classifiers, RAG and multi-agent systems.

## Packages and tools

- [DSPy](https://dspy.ai) — Framework for programming LLM pipelines and optimising their prompts automatically; inspired Databricks' agent framework. · area: ai-llm
- [MLflow](https://mlflow.org) — ML lifecycle platform whose prompt optimisation tools also shaped the framework. · area: ai-llm
- [Grafana](https://grafana.com) — Metrics dashboards that engineers used before the agent existed. · area: observability
- [MySQL](https://www.mysql.com) — The OLTP engine behind the debugged fleet (InnoDB status, slow-query logs). · area: databases-orms

## Worth learning next

- Build a small read-only "DB doctor" tool set for Postgres or MySQL (slow-query log, `pg_stat_statements`, lock waits) and expose it to an agent over MCP, with RPC-level permissions.
- Snapshot-replay evaluation: record real incident inputs and expected diagnoses, then score each agent change with an LLM judge before shipping.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-ai-transformed-database-debugging
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b94294b3956372)
