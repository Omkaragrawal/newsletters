---
title: "Google Cloud Developers Newsletter - December 2026"
source: "Google Cloud Developers Newsletter"
date: 2026-12-11
topic: cloud-aws
tags: [google-cloud, agents, cloud-run, observability, mcp]
link: ""
gmail_thread: "1a2631ddcf308514"
---

## Summary
The monthly Google Cloud developer roundup, themed on moving AI agents from prototype to production: latency, observability, UI delivery and secure tooling. Releases include two new Gemini 4 model tiers (one for fast coding agents, one for enterprise workloads), the A2UI 1.0 declarative agent-UI standard hosted on Cloud Run, BigQuery AI.AGG for natural-language semantic aggregation over millions of rows, and agent observability that tracks reasoning traces, tokens and cost for BigQuery, ADK and LangGraph agents. A customer case study describes about 50 domain agents orchestrated on Cloud Run.

## Key takeaways
- Pick model tiers by latency and reasoning budget instead of defaulting to the biggest model.
- Agent observability is becoming a standard cloud feature: trace multi-step reasoning, token use and cost per run.
- The case-study pattern: host agent tools as small Cloud Run microservices so they scale and run in isolation on demand.
- BigQuery AI.AGG runs LLM aggregation as managed map-reduce inside SQL. Useful for summarizing large text columns.
- Learning resources: a secure MCP server codelab (auth and guardrails), deploying ADK agents on Cloud Run with traffic shifting and load tests, and harness patterns for coding agents.
- Gemini 4 Neon is listed at $3 per million input tokens and $15 per million output tokens with a 1 million token context window.

## Links

### New and Shiny

- [Gemini 4 Hydrogen: everyday coding and agentic workflows for developers](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-4-hydrogen/) — Google's launch post for Hydrogen, a model tuned for routine coding, debugging and agent loops with four selectable thinking levels. It is offered through the Gemini API, AI Studio, Android Studio, Gemini for business and Antigravity.
- [Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) — Announces Neon as a cheaper frontier-class model for hard coding, knowledge work and science, priced at $3 and $15 per million input and output tokens with a 1M token context. It ships in the Gemini API, AI Studio, Antigravity and the Gemini app.
- [Google Antigravity](https://antigravity.google/) — Home page of Google's agent-first development platform for building and running Gemini-powered agents, available as a desktop app, IDE, CLI and Python SDK at no cost.
- [Google Cloud Developer plugin now available in Antigravity Marketplace](https://cloud.google.com/blog/topics/developers-practitioners/google-cloud-developer-plugin-now-available-in-antigravity-marketplace) — The plugin gives coding agents Google Cloud skills, guardrails and live docs through a pre-authorised Developer Knowledge MCP server, installed in one click or one CLI command. A routing skill pulls further skills from the google/skills repo when needed.
- [A2UI 1.0: Build delightful, fast, reliable, agentic experiences](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/) — A2UI is an open protocol that lets agents answer with interactive screens drawn by each app's own native components. Version 1.0 adds two-way function calls and accessibility support, and Cloud Run is one hosting option for agents registered with Gemini Enterprise.
- [Semantic data aggregation with BigQuery and AI.AGG](https://cloud.google.com/blog/products/data-analytics/semantic-data-aggregation-with-bigquery-and-ai-agg) — Introduces the preview AI.AGG function, which applies a plain-language instruction across millions of rows in one GoogleSQL query. BigQuery batches rows to fit Gemini's context, processes batches in parallel and recursively merges the partial results into one answer per group.
- [Enterprise AI agent observability with BigQuery and Looker](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker/) — Describes unified tracing and evaluation for Google's own data agents and custom ADK or LangGraph agents. Telemetry lands in BigQuery tables you own, with one-line SDK instrumentation for custom agents, and is analysed in Looker dashboards.

### AI spotlight

- [Authentic Brands Group: Auth AI and Gemini innovation across brands](https://cloud.google.com/transform/authentic-brands-group-auth-ai-gemini-innovation-across-brands) — Profiles AuthOS, the company's internal AI platform of about 50 connected agents and tools grounded in brand and business data on Gemini, with a modular, layered-security design. It stays high level and points to a companion blueprint piece for the full architecture.

### Learn with Google AI

- [Build, Secure, and Deploy an MCP Server on Google Cloud](https://codelabs.developers.google.com/secure-mcp-server-gcp) — Codelab that builds a stateless Python MCP server with Google Cloud tools, then deploys it to Cloud Run and GKE Autopilot. It covers IAM-enforced OIDC auth, least-privilege service accounts, Workload Identity and managed TLS, and suggests Identity-Aware Proxy for production.
- [Deploy, Manage, and Observe ADK Agent on Cloud Run](https://codelabs.developers.google.com/deploy-manage-observe-adk-cloud-run) — Codelab that deploys an ADK agent to Cloud Run with a Cloud SQL Postgres session store, then practises gradual revision rollouts, load testing autoscaling and tracing runs in Cloud Trace.
- [Practical Harness Engineering with Google Antigravity](https://codelabs.developers.google.com/harness-engineering-antigravity) — Codelab on wrapping coding agents in guardrails (sandboxes, containers, permission rules, classifier hooks) so they can run for long periods safely, and on steering them with short instruction files, skills, tests and notifications.

### In Case You Missed It

- [google/skills](https://github.com/google/skills) — Google's official repository of agent skill files for its products, grouped by area such as cloud infrastructure, AI, databases, developer tools and security, plus plugins for agent harnesses.

## Packages and tools

- [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-4-hydrogen/) — New fast Gemini 4 tier for everyday coding and agent workflows · area: ai-llm
- [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) — New lower-cost frontier Gemini 4 tier for enterprise and complex coding work · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic development platform, now with a plugin marketplace · area: ai-llm
- [google-cloud-developer plugin](https://cloud.google.com/blog/topics/developers-practitioners/google-cloud-developer-plugin-now-available-in-antigravity-marketplace) — Official Google Cloud plugin for coding agents, now pre-installed in Cloud Shell and listed in the Antigravity Marketplace · area: devops-infra
- [Cloud Shell](https://cloud.google.com/shell) — Browser-based Google Cloud terminal that now ships with the Google Cloud plugin · area: cli-terminal
- [A2UI](https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/) — Open declarative protocol for agent-generated UI; 1.0 is the first stable release · area: frontend-ui
- [Cloud Run](https://cloud.google.com/run) — Serverless container platform used to host A2UI agents, ADK agents and agent tool microservices · area: devops-infra
- [BigQuery](https://cloud.google.com/bigquery) — Data warehouse gaining the AI.AGG semantic aggregation function and agent telemetry tables · area: databases-orms
- [Looker](https://cloud.google.com/looker) — BI tool used for agent observability dashboards · area: observability
- [Agent Development Kit (ADK)](https://google.github.io/adk-docs/) — Google's agent framework; ADK agents can now report traces, tokens and cost to BigQuery · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework also supported by the new agent observability · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol for agent tools; the codelab shows how to secure an MCP server · area: ai-llm
- [google/skills](https://github.com/google/skills) — Open-source catalogue of 200+ agent skills for Google products · area: ai-llm

## Worth learning next
- Authentication and authorization patterns for production MCP servers
- OpenTelemetry-based tracing for LangGraph/ADK agents

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2631ddcf308514)
