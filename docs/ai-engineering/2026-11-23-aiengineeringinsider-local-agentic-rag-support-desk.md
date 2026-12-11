---
title: "Build a Local Agentic RAG Support Desk: A Practical Walkthrough"
source: "AI Engineering Insider"
date: 2026-11-23
topic: ai-engineering
tags: [rag, agents, langgraph, human-in-the-loop, prompt-injection, hybrid-search]
link: "https://aiengineeringinsider.substack.com/p/build-a-local-agentic-rag-support"
---

## Summary

A step-by-step build of a customer support assistant that runs fully locally with small Ollama models, LangGraph, Chroma and SQLite. It answers policy questions with section citations, looks up orders through tools, prepares refunds that a human must approve, and resists prompt injection. The main lesson is that every decision a small model got wrong in testing was moved into deterministic code.

## Key takeaways

- Chunk documents by section rather than token count and prepend a one-line context header (title, policy ID, section); every chunk gets a stable citable ID.
- Hybrid retrieval: dense (nomic-embed-text with `search_document:`/`search_query:` prefixes) plus BM25 fused with reciprocal rank fusion, then cross-encoder reranking; build BM25 from the same stored chunks so IDs match.
- Tools own identity and business rules: customer identity comes from run config, never from the model; "not found" and "not yours" return the same error; eligibility rules live in code and return the policy sections they applied.
- Route with regex first for costly intents (human handoff, order intents, order numbers), then a 1B model with JSON-schema-constrained output plus guards; the small model invented order numbers otherwise.
- Small models copy `[1]` reliably but mangle long IDs: generate with numbered sources and map them back in code; verify numbers, citations and link hosts before showing an answer, with one retry then a human handoff.
- Refunds are a fixed graph step with `interrupt()` and a checkpointer, so a specialist approves the exact tool call before it runs.

## Worth learning next

- Reciprocal rank fusion and cross-encoder reranking in a Node.js RAG service.
- Human-in-the-loop approval for agent tool calls (checkpoint, pause, resume) and how to model it as a durable workflow.
