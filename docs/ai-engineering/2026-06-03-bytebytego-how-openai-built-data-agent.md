---
title: "How OpenAI Built Its Data Agent"
source: "ByteByteGo"
date: 2026-06-03
topic: ai-engineering
tags: [ai-agents, text-to-sql, context-engineering, rag, data-platform, codex]
link: "https://blog.bytebytego.com/p/how-openai-built-its-data-agent"
gmail_thread: "19e8df9d71c97388"
---

## Summary

Based on a conversation with OpenAI's Head of Data Platform Engineering, this issue explains the internal agent that answers plain-English data questions across a platform of 1.5 exabytes and 90,000 datasets. The agent itself is deliberately "vanilla": one model, a runtime loop, a curated set of 13 tools and a context-assembly layer, with no router or fine-tuning. Reliability comes from six layers of context prepared offline, chiefly per-table descriptions built from usage history, owner annotations and a nightly Codex job that reads pipeline code. It also covers three internal Codex uses (a two-month cross-cloud migration, unattended patch releases for forked open-source tools, support triage) and five lessons for teams building domain agents.

## Key takeaways

- Invest in the data foundation before the agent: a unified lake, every table produced from one monorepo, enforced naming conventions, and owner, criticality and freshness annotations are what make a simple agent reliable.
- Fewer tools beat more: about 40 overlapping tools confused the model; capping at roughly 13 with no two doing the same job fixed tool selection.
- Don't embed every historical query as context; rank queries by trust (heavily used dashboard queries by data scientists high, one-off exploration low) so the model imitates good patterns.
- Schemas alone can't tell near-identical tables apart (both have `user_id`, one includes logged-out users); merge usage metadata, human annotations and code-derived descriptions into one embedded description per table.
- A nightly Codex job reads the pipeline code behind each table in batches of 100-200 tables (5-10 minutes per table) to record what it contains, how it is derived and when to prefer it over a look-alike.
- Give the agent the goal, not step-by-step procedures; prescriptive prompts produced worse answers than high-level guidance with good context.
- Request flow is three steps: embed the question with the same model used offline, assemble context via hybrid (semantic plus exact text) search plus scoped memory and access-controlled document retrieval, then loop the model over SQL execution until the result checks out.
- Codex migrated about 10,000 DAGs, 90,000 tables and 600 PB between clouds in about two months, with a custom system for dependency ordering and dual-cloud consistency during cutover; a Codex release agent has shipped forked Spark/Kafka/Flink patches unattended for 3-4 months without incident.

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used for table enrichment, migration PRs, patch releases and support fixes · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Open protocol through which the data agent is reachable from the Codex CLI · area: ai-llm
- [Apache Airflow](https://github.com/apache/airflow) — Workflow orchestrator; the agent queries it for runtime context · area: devops-infra
- [Apache Spark](https://github.com/apache/spark) — Big data engine; one of the forked tools the release agent patches · area: databases-orms
- [Apache Kafka](https://github.com/apache/kafka) — Event streaming platform, also run as an internal fork · area: messaging-queues
- [Apache Flink](https://github.com/apache/flink) — Stream processing engine, internal fork patched by the release agent · area: messaging-queues

## Worth learning next

- Building a metadata catalogue (lineage, owners, freshness) and per-table descriptions as the retrieval corpus for a text-to-SQL agent.
- Hybrid search (BM25 plus vectors) and access-controlled retrieval for internal documents.
- Safe large-scale migrations of dependent pipelines: topological ordering and dual-write or replication during cutover.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-openai-built-its-data-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8df9d71c97388)
