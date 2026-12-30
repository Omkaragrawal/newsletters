---
title: "TDS Daily: Setting the table for AI (plus: share Claude dashboards without oversharing)"
source: "Towards Data Science"
date: 2026-12-24
topic: ai-engineering
tags: [digest, data-engineering, row-level-security, human-in-the-loop, langgraph, ai-security]
link: ""
gmail_thread: "1a2a5236b3f7bd86"
---

## Summary

A Towards Data Science daily digest that lists articles by title only. The lead piece is a seven-step path to making production data tables usable by AI, from a data catalog through to evals; others cover sharing Claude-built dashboards on Google Cloud with row-level security, pausing a LangGraph agent for human approval and resuming it after a shutdown, Spark 4.3 features, and checkable symbolic reasoning with Prolog. Editor's picks cover defending AI assets, why more data can make agents less reliable, and hiding secrets from coding agents.

## Key takeaways

- Getting data "AI-ready" is a pipeline, not a model problem: the lead piece runs from cataloguing production tables through to evals, so AI answers over company data are only as trustworthy as the table documentation and checks behind them.
- When sharing AI-built dashboards, enforce row-level security in the warehouse rather than in the dashboard, so each viewer only sees their own rows.
- Human-approval steps in agents need durable state: a paused LangGraph agent should survive a process shutdown and resume from its checkpoint.
- Giving agents more data can lower reliability, and coding agents should be kept away from secrets: two editor's picks argue for narrower, cleaner context.
- Pairing an LLM with Prolog makes answers checkable, because the reasoning becomes symbolic rules a machine can verify.

## Links

### Today's latest

- [7 Steps to AI-Ready Production Tables, From Data Catalog to Evals](https://towardsdatascience.com/7-steps-to-ai-ready-production-tables-from-data-catalog-to-evals/) — A seven-step process for preparing production tables for AI use, starting with a data catalog and ending with evals. (not read: from issue text)
- [How to Share Claude Dashboards With Row-Level Security on Google Cloud](https://towardsdatascience.com/how-to-share-claude-dashboards-with-row-level-security-on-google-cloud/) — Sharing Claude-built dashboards on Google Cloud so row-level security limits what each viewer can see. (not read: from issue text)
- [How to Pause a LangGraph Agent for Human Approval and Resume It After a Shutdown](https://towardsdatascience.com/how-to-pause-a-langgraph-agent-for-human-approval-and-resume-it-after-a-shutdown/) — Interrupting a LangGraph agent for a human decision and resuming it from saved state after a restart. (not read: from issue text)
- [5 Spark 4.3 Features You Can Use Now, From ASOF JOIN to ZIP Reads](https://towardsdatascience.com/5-spark-43-features-you-can-use-now-from-asof-join-to-zip-reads/) — Five new Apache Spark 4.3 features, including ASOF JOIN and reading ZIP files. (not read: from issue text)
- [Fully Symbolic Reasoning with LLMs (OpenAristotle)](https://towardsdatascience.com/how-prolog-makes-llm-answers-checkable-openaristotle/) — A project that uses Prolog to make LLM answers checkable through symbolic reasoning. (not read: from issue text)

### Editor's picks

- [Protecting Your AI Crown Jewels: 3 Defense Principles](https://towardsdatascience.com/protecting-your-ai-crown-jewels-3-defense-principles/) — Three principles for protecting an organisation's key AI assets. (not read: from issue text)
- [Why Giving AI Agents More Data Can Actually Make Them Less Reliable](https://thenewstack.io/ai-agent-data-reliability/) — The New Stack on how extra data can reduce agent reliability. (not read: from issue text)
- [Hide Secrets from Your Coding Agent](https://codecut.insightmediagroup.io/quick-tips-polars-2-0-run-lazy-queries-1-4x-faster-with-no-code-changes-2) — CodeCut quick tip on keeping secrets out of a coding agent's reach; the issue's URL slug names a different tip, so the target may not match the title. (not read: from issue text)

### Learning corner

- [Claude Code roadmap](https://roadmap.sh/claude-code) — roadmap.sh learning path from prompting to agentic workflows with MCP, hooks, plugins and subagents. (not read: from issue text)

## Packages and tools

- [LangGraph](https://www.langchain.com/langgraph) — Agent framework with checkpoints and interrupts for human-in-the-loop steps. · area: ai-llm
- [Apache Spark](https://spark.apache.org/) — Distributed data processing engine; 4.3 adds ASOF JOIN and ZIP reads. · area: databases-orms
- [SWI-Prolog](https://www.swi-prolog.org/) — Prolog implementation, the logic language used to make LLM reasoning checkable. · area: ai-llm

## Worth learning next

- Durable human-approval steps for agents: checkpointing state so an approval can arrive after a restart.
- Row-level security in PostgreSQL or BigQuery as the enforcement point for any AI-generated report.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a5236b3f7bd86)
