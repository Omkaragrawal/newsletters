---
title: "LangChain, LangGraph, LangSmith, LangServe, Langflow, Langfuse, LangMem and LangExtract"
source: "AI Engineering Insider"
date: 2026-11-17
topic: ai-engineering
tags: [langchain, langgraph, llm-observability, agent-memory, structured-extraction, evals]
link: "https://aiengineeringinsider.substack.com/p/langchain-langgraph-langsmith-langserve"
gmail_thread: "1a1e816c1bcb7553"
---

## Summary

A map of eight "Lang*" tools as of November 2026: what each does, who maintains it, and whether to use it in a new project. It frames them as layers (build, run, observe, plus memory and extraction specialists) and closes with three recommended stacks for a small team, a regulated self-hosting team and a platform team.

## Key takeaways

- LangChain 1.0 is now a thin agent harness (`create_agent`) with middleware hooks (PII redaction, summarisation, human approval) and a no-breaking-changes promise until 2.0; if you need a fixed order of steps, move to a graph.
- LangGraph is the runtime: typed shared state, nodes, edges and a checkpointer give durable execution, interrupts and replay; design the state schema first instead of one giant messages list.
- LangServe is deprecated; its successor is LangSmith Agent Server (formerly LangGraph Platform), or simply a FastAPI service around a compiled graph with a Postgres checkpointer.
- LangSmith and Langfuse (open source, self-hostable, now owned by ClickHouse) both do tracing; the real payoff is an eval dataset of real failures run on every PR.
- Long-term memory is mainly a correctness and privacy problem; plan correction and deletion before storage. LangMem is still pre-1.0.
- Google's LangExtract grounds every extracted value to character offsets in the source; values without offsets are likely hallucinations.

## Links

### Sources
- [LangChain and LangGraph 1.0 announcement](https://www.langchain.com/blog/langchain-langgraph-1dot0) — LangChain's October 2025 post launching 1.0 of both frameworks: LangChain as a simpler agent loop with middleware, LangGraph as the lower-level runtime with durable state and human-in-the-loop, and no breaking changes until 2.0.
- [LangChain v1 release notes](https://docs.langchain.com/oss/python/releases/langchain-v1) — Docs page covering the `create_agent` builder with middleware, standard content blocks across providers, and the slimmed `langchain` namespace with legacy pieces moved to `langchain-classic`.
- [LangGraph v1 release notes](https://docs.langchain.com/oss/python/releases/langgraph-v1) — Explains that v1 is a stability release that keeps the graph APIs and execution model, and deprecates `create_react_agent` in favour of LangChain's `create_agent`.
- [LangServe repository and deprecation notice](https://github.com/langchain-ai/langserve) — The repo for serving LangChain runnables as FastAPI REST endpoints, marked deprecated since November 2024 with only community bug fixes accepted.
- [LangSmith Agent Server docs](https://docs.langchain.com/langgraph-platform) — LangSmith's deployment overview, describing Agent Server as framework-agnostic with cloud, hybrid, self-hosted and standalone options.
- [LangChain renamed LangSmith Deployment to Agent Server (PricingSaaS)](https://pricingsaas.com/news/article/langchain-renamed-langsmith-deployment-to-agent-server) — Reports the rename on LangChain's pricing page as label-only, with prices and allowances unchanged.
- [Langfuse joins ClickHouse](https://langfuse.com/blog/announcing-acquisition) — Langfuse announces its acquisition by ClickHouse and says open-source licensing, self-hosting, cloud and support stay the same.
- [LangMem SDK launch](https://www.langchain.com/blog/langmem-sdk-launch) — LangChain's February 2025 launch of a long-term memory library that extracts semantic, procedural and episodic memories from conversations, works with any store and plugs into LangGraph.
- [LangMem status review, June 2026 (Ry Walker)](https://rywalker.com/research/langmem) — An independent profile of LangMem comparing it with Mem0 and Zep; it suits LangGraph teams but is still pre-1.0, with no PyPI release since October 2025.
- [Introducing LangExtract (Google Developers Blog)](https://developers.googleblog.com/en/introducing-langextract-a-gemini-powered-information-extraction-library/) — Google's July 2025 launch of an open-source Python library that turns unstructured text into structured data, maps every extracted value to exact character offsets, and uses few-shot examples and chunking.
- [IBM to acquire DataStax (The New Stack)](https://thenewstack.io/ibm-to-acquire-datastax-to-boost-watsonx-ai-development/) — News that IBM would buy DataStax and fold its Cassandra database and the Langflow low-code tool into watsonx.
- [Langflow 1.9 release](https://langflow.org/blog/langflow-1-9) — Release post for Langflow 1.9 with an in-app assistant, a terminal toolkit for versioning and deploying flows, and MCP support for IDEs and coding agents.
- [Langflow MCP integration](https://www.langflow.org/blog/introducing-mcp-integration-in-langflow) — Langflow's 2025 announcement that it now works both as an MCP client, using existing MCP servers as agent tools, and as an MCP server that exposes your flows as tools and your files as resources to clients like Claude Desktop.

## Packages and tools

- [LangChain](https://github.com/langchain-ai/langchain) — Agent framework; 1.0 cut the package to a thin `create_agent` harness with middleware (PII redaction, summarisation, human approval) and moved older APIs to `langchain-classic`. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph runtime under LangChain agents with typed state, checkpointing, durable execution, interrupts and streaming; 1.0 shipped with LangChain 1.0. · area: ai-llm
- [LangSmith](https://www.langchain.com/langsmith) — LangChain's commercial tracing, dataset, evaluator and annotation platform; `@traceable` can wrap OpenAI and Anthropic SDK calls. · area: observability
- [LangSmith Agent Server](https://docs.langchain.com/langgraph-platform) — Successor to LangServe (formerly LangGraph Cloud, LangGraph Platform and LangSmith Deployment); needs a LangSmith licence even when self-hosted. · area: devops-infra
- [LangServe](https://github.com/langchain-ai/langserve) — Deprecated since November 2024; serves runnables as REST endpoints and should not be used for new projects. · area: web-frameworks
- [Langfuse](https://github.com/langfuse/langfuse) — Open-source, self-hostable LLM tracing and evals; acquired by ClickHouse in January 2026, with v3 storing data in ClickHouse. · area: observability
- [LangMem](https://github.com/langchain-ai/langmem) — Long-term memory library for extracting and retrieving agent memories; still pre-1.0 (0.0.30). · area: ai-llm
- [LangExtract](https://github.com/google/langextract) — Google's grounded structured-extraction library that ties each value to source character offsets; works with Gemini and local models. · area: ai-llm
- [Langflow](https://github.com/langflow-ai/langflow) — MIT-licensed visual flow builder now under IBM via DataStax; 1.9 added flow versioning and 1.12 added OpenTelemetry export, with MCP support both ways. · area: ai-llm
- [ClickHouse](https://github.com/ClickHouse/ClickHouse) — Columnar database that acquired Langfuse and backs its v3 data layer. · area: databases-orms
- [FastAPI](https://github.com/fastapi/fastapi) — Suggested as a plain alternative to Agent Server: a FastAPI service around a compiled graph. · area: web-frameworks
- [PostgreSQL](https://www.postgresql.org) — Recommended LangGraph checkpointer store for self-hosted deployments. · area: databases-orms
- [Redis](https://redis.io) — Named among the building blocks for self-hosted agent deployments. · area: databases-orms
- [Kubernetes](https://kubernetes.io) — Named for running self-hosted agent services. · area: devops-infra
- [OpenTelemetry](https://opentelemetry.io) — Trace export format supported by Langflow 1.12. · area: observability
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io) — Tool protocol Langflow supports as both client and server. · area: ai-llm

## Worth learning next

- LangGraph.js (or an equivalent state-machine approach) for agent workflows in Node.js.
- Set up Langfuse self-hosted tracing plus a small eval dataset for an LLM feature.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/langchain-langgraph-langsmith-langserve
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e816c1bcb7553)
