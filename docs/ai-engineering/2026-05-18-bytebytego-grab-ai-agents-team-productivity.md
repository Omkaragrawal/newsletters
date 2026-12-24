---
title: "How Grab is Using AI Agents to Boost Team Productivity"
source: "ByteByteGo"
date: 2026-05-18
topic: ai-engineering
tags: [multi-agent, case-study, agent-guardrails, context-management, langgraph, data-engineering]
link: "https://blog.bytebytego.com/p/how-grab-is-using-ai-agents-to-boost"
gmail_thread: "19e3bbb379063b7a"
---

## Summary

ByteByteGo walks through how Grab's Analytics Data Warehouse team, which owns over 15,000 tables queried by about 1,000 people a month, built a Slack-based multi-agent system to answer the questions that were eating two days a week of their best engineers' time. The design separates the reasoning LLM ("brain") from specialised tool-using agents ("hands") and splits traffic into a read-only investigation pathway (Classifier, Data, Code Search and On-call agents plus a Summarizer) and a write pathway (one Enhancement Agent that opens merge requests for human approval). The stack is FastAPI, LangGraph, Redis and PostgreSQL, pulling from Grab's internal catalog, data-quality and pipeline-status platforms. Most of the article covers what broke in production and how they fixed it: context overflow, tool bloat, risky execution and user trust, plus a feedback loop that turns reviewer annotations into evals.

## Key takeaways

- Split by risk: read-only investigations can run with light oversight, but anything that changes production pipelines goes through a separate, semi-automated path where the agent opens a merge request and a human approves.
- Fewer, tighter tools win: 30+ tools with verbose API-style descriptions bloated every prompt and hurt speed and quality; trimming descriptions to what the model needs for decisions and truncating outputs gave a big responsiveness gain.
- Manage context at every handoff: count tokens in real time (tiktoken), summarise older messages near the limit while keeping recent ones, and have a small model extract only the relevant code snippets before passing work to the next agent.
- Layered SQL guardrails: classify inputs for PII and scope, validate every query for PII columns, DELETE/DROP and missing partition filters, enforce timeouts, and block direct commits to main.
- Post answers immediately with an "unreviewed" label instead of holding them for approval; holding them created a new bottleneck, while labelling kept speed and set expectations.
- Turn reviewer actions (approve, reject, refine, re-route, annotate) into offline test cases and tracked quality metrics, otherwise the system stays frozen at its launch quality; the result was an order-of-magnitude drop in resolution time.

## Links

- [From firefighting to building: how AI agents restored our team's core productivity](https://engineering.grab.com/from-firefighting-to-building) — Grab Engineering's own write-up of the multi-agent support system for its data warehouse team, the source for this article. (not read: fetch limit)
- [What is an AI Agent](https://bytebytego.com/guides/what-is-an-ai-agent/) — ByteByteGo's visual explainer of how an agent combines an LLM with tools, memory and a reasoning loop. (not read: fetch limit)

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Framework for stateful, cyclical multi-agent workflows; used to let Grab's agents loop back and hand off tasks. · area: ai-llm
- [FastAPI](https://github.com/fastapi/fastapi) — Python web framework serving the agent system's requests. · area: web-frameworks
- [tiktoken](https://github.com/openai/tiktoken) — OpenAI's tokenizer, used to track token counts per message in real time. · area: ai-llm
- [Redis](https://redis.io/) — Caching and real-time session state for the agents. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Stores conversation history and agent metadata as persistent memory. · area: databases-orms
- [Apache Airflow](https://airflow.apache.org/) — Pipeline orchestrator whose status the On-call Agent checks. · area: devops-infra

## Worth learning next

- Design an internal-support agent in Node.js with separate read-only and write paths, and a SQL validator that rejects queries without partition filters.
- Practise context compaction between agent handoffs: token budgeting, summarising old turns and extracting only relevant tool output.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-grab-is-using-ai-agents-to-boost
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3bbb379063b7a)
