---
title: "Why Use Haystack Instead of Other AI Agent Frameworks?"
source: "AI Engineering Insider"
date: 2026-11-29
topic: ai-engineering
tags: [agents, rag, haystack, langgraph, frameworks]
link: "https://aiengineeringinsider.substack.com/p/why-use-haystack-instead-of-other"
gmail_thread: "1a22847cc07946ed"
---

## Summary

Positions Haystack (deepset's open-source orchestration framework) against LangGraph, CrewAI, AutoGen and LlamaIndex, arguing they solve different problems rather than competing head-on. Haystack's strength is modular, explicit pipelines for retrieval-heavy systems; the post also sketches a framework-agnostic agent runtime interface to avoid lock-in.

## Key takeaways

- Haystack splits a RAG app into swappable components: converters, cleaners, embedders, document stores, retrievers, rerankers, generators and agents.
- Pick by problem: Haystack for document/retrieval pipelines, LangGraph for stateful workflows with retries, checkpoints and human approval, CrewAI for role-based multi-agent work, LlamaIndex for data ingestion and indexing; for new Microsoft-stack projects look at Microsoft's Agent Framework rather than legacy AutoGen.
- Frameworks can be combined, e.g. Haystack for retrieval inside a LangGraph-controlled workflow.
- Custom components let pipelines call existing services (Postgres, internal REST APIs, permission checks, PII filtering).
- An adapter layer (`run`, `get_state`, `register_tool`) can reduce lock-in, but execution models, state, streaming and tool schemas differ, so it should only standardise common capabilities.
- No framework removes the need for evaluation, observability, access control and failure handling.

## Links

- [Haystack documentation](https://docs.haystack.deepset.ai/) — The official docs home for Haystack, pointing to guides on building agents and retrieval pipelines, an introduction and the Python API reference.

## Packages and tools

- [Haystack](https://github.com/deepset-ai/haystack) — deepset's open-source orchestration framework that builds RAG and agent apps from swappable components (converters, embedders, document stores, retrievers, rerankers, generators) joined in explicit pipelines. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Stateful graph orchestration with conditional routing, retries, checkpoints and human approval; suggested as the workflow controller around Haystack retrieval. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Role-based multi-agent framework, the better fit when the main need is coordinating specialised agents. · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft's conversational multi-agent framework, now described as the legacy option. · area: ai-llm
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — Microsoft's newer agent framework, recommended over AutoGen for new Microsoft-stack projects. · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — Data-centric framework for ingestion, indexing, query engines and agents over enterprise data. · area: ai-llm
- [PostgreSQL](https://www.postgresql.org) — Structured customer data store in the suggested support-agent project, reachable from a custom Haystack component. · area: databases-orms
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io) — Suggested for standardised tool integration in the combined project. · area: ai-llm
- [LangSmith](https://www.langchain.com/langsmith) — LangChain's tracing and eval platform, one of two observability options named. · area: observability
- [OpenTelemetry](https://opentelemetry.io) — Open tracing standard, the other observability option named. · area: observability
- [Ragas](https://github.com/explodinggradients/ragas) — RAG evaluation library suggested for the project. · area: testing
- [DeepEval](https://github.com/confident-ai/deepeval) — LLM evaluation framework suggested as an alternative to Ragas. · area: testing

## Worth learning next

- LangGraph state/checkpoint concepts, and the equivalent options in the JS/TS ecosystem (LangGraph.js, Vercel AI SDK) for a Node.js backend.
- RAG evaluation tooling (RAGAS, DeepEval) and OpenTelemetry tracing for agent pipelines.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/why-use-haystack-instead-of-other
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22847cc07946ed)
