---
title: "TDS Daily: Your LLM judge is wrong sometimes"
source: "Towards Data Science"
date: 2026-12-30
topic: ai-engineering
tags: [llm-as-judge, evals, prompt-engineering, claude-code, scylladb]
link: ""
gmail_thread: "1a2c408d2c8c5b79"
---

## Summary

A Towards Data Science daily digest led by a piece on estimating an AI application's true quality when the LLM judge grading it is itself imperfect. Other new articles cover a grid prompt that made Gemini storyboard shots more distinct, what dedicated extraction models give you over cheap general LLMs, and how one equals sign in a filename flipped a Claude pass-rate comparison. Editor's picks include design choices behind a Claude Code agent that edits YouTube Shorts, Tiket.com replacing Postgres with ScyllaDB for 200x lower write delays, and writing one Narwhals function for pandas, Polars and DuckDB. The subject line also teases that retries hid a 57% failure rate.

## Key takeaways

- An LLM judge's verdicts are measurements with error: treat its pass rate as a noisy estimate and correct it using how often the judge agrees with human labels, rather than reporting the raw judged score as true quality.
- Retries can mask how often a call actually fails (the issue's teaser: a 57% underlying failure rate), so log and alert on first-attempt success, not only final success.
- Benchmarks of LLM behaviour can hinge on trivial input details (one character in a filename reversed a measured gap), so control and vary such details before drawing conclusions.
- Specialised extraction models can beat cheap general LLMs on structured extraction; compare price against accuracy and schema adherence for your own documents.
- For write-heavy workloads where Postgres write latency became the bottleneck, Tiket.com moved to ScyllaDB and reports 200x lower write delays; such migrations trade relational features for write throughput.

## Links

### Today's latest

- [Estimating the True Quality of Your AI Application With an Imperfect LLM Judge](https://towardsdatascience.com/estimating-the-true-quality-of-your-ai-application-with-an-imperfect-llm-judge/) — Mariya Mansurova on adjusting judged quality scores for the judge's own error rate (not read: from issue text)
- [A Grid Prompt Made Gemini Storyboard Shots 1.57x More Distinct](https://towardsdatascience.com/a-grid-prompt-made-gemini-storyboard-shots-157x-more-distinct/) — Daniel Miller on a grid-style prompt that made generated storyboard frames more varied (not read: from issue text)
- [Extraction Models vs. Cheap LLMs: What You Get for the Lower Price](https://towardsdatascience.com/extraction-models-vs-cheap-llms-what-you-get-for-the-lower-price/) — Tomaz Bratanic compares dedicated extraction models with low-cost general LLMs (not read: from issue text)
- [One "Equals" Sign Flips Claude's ChatGPT-Filename Gap From -26 to +117](https://towardsdatascience.com/did-a-chatgpt-filename-hurt-the-pass-rate-it-depends-on-one-equals-sign/) — Shows how a single character in a filename reversed a measured pass-rate difference (not read: from issue text)
- [ShipAI: FlowCheck](https://towardsdatascience.com/flowcheck/) — A project from TDS's ShipAI showcase of real-world AI work (not read: from issue text)
- [Introducing ShipAI](https://towardsdatascience.com/introducing-shipai/) — TDS's new video showcase of applied AI projects (not read: from issue text)

### Editor's picks

- [4 Design Choices Behind Our Claude Code Agent That Edits YouTube Shorts](https://towardsdatascience.com/4-design-choices-behind-our-claude-code-agent-that-edits-youtube-shorts/) — Tomaz Bratanic on how a Claude Code-based agent that edits short videos was designed (not read: from issue text)
- [200X Lower Write Delays: Why Tiket.com Replaced Postgres with ScyllaDB](https://thenewstack.io/tiket-postgres-scylladb-migration/) — The New Stack on Tiket.com's move from Postgres to ScyllaDB for write latency (not read: from issue text)
- [Write one Narwhals function for pandas, Polars, and DuckDB](https://codecut.insightmediagroup.io/narwhals-one-function-any-dataframe-quick) — CodeCut tip on writing dataframe code once that runs on several backends (not read: from issue text)
- [Claude Code Roadmap](https://roadmap.sh/claude-code) — roadmap.sh learning path from prompting to agentic workflows with MCP, hooks, plugins and subagents (not read: from issue text)

## Packages and tools

- [ScyllaDB](https://www.scylladb.com) — Cassandra-compatible wide-column database Tiket.com adopted in place of Postgres for write-heavy data · area: databases-orms
- [Narwhals](https://github.com/narwhals-dev/narwhals) — Compatibility layer that lets one dataframe function run on pandas, Polars and DuckDB · area: utilities
- [Polars](https://pola.rs) — Fast dataframe library, one of the Narwhals backends · area: utilities
- [DuckDB](https://duckdb.org) — In-process analytical database, another Narwhals backend · area: databases-orms
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used to build the video-editing agent · area: ai-llm

## Worth learning next

- Calibrating an LLM judge against a small human-labelled set before trusting eval dashboards for your agents.
- Measuring first-attempt success and retry counts in a Node.js service's outbound calls (metrics per attempt, not per request).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c408d2c8c5b79)
