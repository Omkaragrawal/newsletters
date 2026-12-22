---
title: "TDS Daily: Guard your AI crown jewels (plus judging text-to-SQL for less)"
source: "Towards Data Science"
date: 2026-12-19
topic: ai-engineering
tags: [ai-security, llm-evaluation, agent-harness, evals, duckdb, digest]
link: ""
gmail_thread: "1a28b63f50b422a3"
---

## Summary

A Towards Data Science daily digest of links. The lead pieces cover three defence principles for protecting an organisation's most valuable AI assets, a hybrid text-to-SQL evaluation method that aims to match an LLM judge's accuracy at lower cost, and a cost break-even for agent harnesses. The rest covers class bias in untrained networks, an agent's failed first fix, building an AI-native team, testing AI-written code, and DuckDB 2.0 vs Polars 2.2 on larger-than-RAM data. The email carries only titles and bylines, so every item is summarised from its headline.

## Key takeaways

- Evaluating text-to-SQL doesn't have to mean an LLM judge on every query: a hybrid approach (cheap deterministic checks first, the judge only where they can't decide) can keep accuracy high at a lower cost.
- Agent harness choice is a cost question: compare a harness's price against what each failed run costs you (the article frames a $25-per-failure break-even).
- When agents query databases directly, teams need shared governance over data origin, access and purpose; a common split is Postgres for transactions and ClickHouse for event analytics.
- AI-generated code shifts the burden to test data: if the test data is weak, passing tests say little about whether the code works.

## Links

- [Protecting Your AI Crown Jewels: 3 Defense Principles](https://towardsdatascience.com/protecting-your-ai-crown-jewels-3-defense-principles/) — Three principles for defending an organisation's most valuable AI models, data and systems. (not read: from issue text)
- [Hybrid Text-to-SQL Evaluation: High Accuracy at a Lower Cost than an LLM Judge](https://towardsdatascience.com/hybrid-text-to-sql-evaluation-high-accuracy-for-lower-cost-than-an-llm-judge/) — An evaluation scheme for text-to-SQL that mixes cheaper checks with an LLM judge to cut cost while keeping accuracy. (not read: from issue text)
- [Freehand vs. Codex: The $25-Per-Failure Break-Even for Agent Harnesses](https://towardsdatascience.com/freehand-vs-codex-the-25-per-failure-break-even-for-agent-harnesses/) — Compares a hand-built agent loop with Codex and works out at what cost per failure a harness pays off. (not read: from issue text)
- [Why Untrained Neural Networks Favor One Class Even on Balanced Data](https://towardsdatascience.com/why-untrained-neural-networks-favor-one-class-even-on-balanced-data/) — Explains why a freshly initialised network leans towards one class before training, even with balanced data. (not read: from issue text)
- [Why an AI Agent's First Fix Failed Its Test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — A project write-up on a data-pipeline debugging agent whose first proposed fix failed its test, and what that revealed. (not read: from issue text)
- [What EDB and Altinity Want to Make Boring About AI Databases](https://thenewstack.io/edb-altinity-postgres-clickhouse-kubecon/) — The New Stack episode: Postgres for transactions with ClickHouse for analytics, running Postgres on Kubernetes with CloudNativePG, and governance as agents query databases directly. (not read: from issue text)
- [5 Practices to Build an AI-Native Team, From RACE Prompts to Governance](https://towardsdatascience.com/5-practices-to-build-an-ai-native-team-from-race-prompts-to-governance/) — Five team practices for adopting AI, from a structured prompt format to governance. (not read: from issue text)
- [AI Wrote the Code. Can Your Test Data Tell You If It Works?](https://thenewstack.io/protecting-enterprise-ai-data/) — The New Stack on whether test data is good enough to validate AI-written code. (not read: from issue text)
- [Which Is Better for Big Data? DuckDB 2.0 or Polars 2.2](https://codecut.insightmediagroup.io/duckdb-vs-polars-larger-than-ram-quick) — CodeCut comparison of DuckDB 2.0 and Polars 2.2 on larger-than-RAM workloads. (not read: from issue text)

## Packages and tools

- [CloudNativePG](https://cloudnative-pg.io/) — Kubernetes operator for running PostgreSQL. · area: databases-orms
- [ClickHouse](https://clickhouse.com/) — Column-oriented database for analytics on large event volumes. · area: databases-orms
- [DuckDB](https://duckdb.org/) — In-process analytical SQL database; version 2.0 compared with Polars. · area: databases-orms
- [Polars](https://pola.rs/) — DataFrame library; version 2.2 compared with DuckDB. · area: utilities
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, compared against a hand-built harness. · area: ai-llm

## Worth learning next

- Build an eval for an LLM feature that runs deterministic checks first and calls an LLM judge only for the undecided cases.
- Running Postgres on Kubernetes with the CloudNativePG operator.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28b63f50b422a3)
