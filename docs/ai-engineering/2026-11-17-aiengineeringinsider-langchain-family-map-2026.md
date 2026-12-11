---
title: "LangChain, LangGraph, LangSmith, LangServe, Langflow, Langfuse, LangMem and LangExtract"
source: "AI Engineering Insider"
date: 2026-11-17
topic: ai-engineering
tags: [langchain, langgraph, llm-observability, agent-memory, structured-extraction, evals]
link: "https://aiengineeringinsider.substack.com/p/langchain-langgraph-langsmith-langserve"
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

## Worth learning next

- LangGraph.js (or an equivalent state-machine approach) for agent workflows in Node.js.
- Set up Langfuse self-hosted tracing plus a small eval dataset for an LLM feature.
