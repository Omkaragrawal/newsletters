---
title: "Why Use Haystack Instead of Other AI Agent Frameworks?"
source: "AI Engineering Insider"
date: 2026-11-29
topic: ai-engineering
tags: [agents, rag, haystack, langgraph, frameworks]
link: "https://aiengineeringinsider.substack.com/p/why-use-haystack-instead-of-other"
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

## Worth learning next

- LangGraph state/checkpoint concepts, and the equivalent options in the JS/TS ecosystem (LangGraph.js, Vercel AI SDK) for a Node.js backend.
- RAG evaluation tooling (RAGAS, DeepEval) and OpenTelemetry tracing for agent pipelines.
