---
title: "Test Agents Using Agents"
source: "Daily Dose of Data Science"
date: 2026-01-21
topic: ai-engineering
tags: [agent-evals, llm-as-judge, agent-memory, data-quality, crewai]
link: "https://blog.dailydoseofds.com/p/test-agents-using-agents"
gmail_thread: "19be22f68b0132de"
---

## Summary

The original January run of a post later re-sent in November (see the [2026-11-28 note](2026-11-28-avichawla-test-agents-using-agents.md)). The main section tests a CrewAI travel-planner agent with LangWatch Scenario: a user-simulator agent converses with it, a judge agent scores the exchange against natural-language criteria, and PyTest runs it all. This edition adds two items the later one lacks: Cognee, an open-source agent memory layer that combines vector search with a graph database and reweights edges from usage, and Cleanlab, an MIT-born library that finds label errors, outliers, duplicates and out-of-distribution samples in any dataset.

## Key takeaways

- Exact-match tests don't fit agents; test them with three roles (agent under test behind an adapter with a `call()` method, a user simulator, a judge with explicit criteria) and run scenarios as ordinary PyTest cases in CI.
- The judge caught a real gap: a criterion required destinations under four hours away, but the agent never asked where the user lives; the fix was prompting it to ask for missing information.
- Vector search alone treats documents as isolated chunks; graph-plus-vector memory (Cognee) also records how facts connect, and feedback can strengthen useful edges and prune stale nodes over time.
- Cognee's flow is four calls: add documents, cognify (build the graph), memify (optimise it from usage), search.
- Data quality caps model quality: ImageNet accuracy stalled near 91% partly because of over 100k mislabeled images; Cleanlab flags such issues from a model's predicted probabilities and embeddings in a few lines.

## Links

- [Cognee](https://github.com/topoteretes/cognee) — Open-source memory layer for agents that builds a knowledge graph alongside embeddings, with composable pipelines (chunking, embedding, entity extraction) and a Memify step that tunes the graph from real usage. (not read: fetch limit)
- [Cleanlab](https://github.com/cleanlab/cleanlab) — Data-centric AI library that detects label issues, outliers, duplicates and out-of-distribution samples in text, image, tabular and audio data, with notebook demos. (not read: fetch limit)
- [Scenario documentation](https://langwatch.ai/scenario) — LangWatch's simulation-based, framework-agnostic agent testing library used for the pipeline. (not read: fetch limit)

## Packages and tools

- [LangWatch Scenario](https://github.com/langwatch/scenario) — Simulation-based agent testing: user simulator, judge agent and `scenario.run`, runnable under PyTest. · area: testing
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent orchestration framework for the travel-planner agent under test. · area: ai-llm
- [pytest](https://pytest.org/) — Test runner for the agent scenarios (`uv run pytest -s`). · area: testing
- [Cognee](https://github.com/topoteretes/cognee) — Graph plus vector memory for AI agents with usage-weighted edges. · area: ai-llm
- [Cleanlab](https://github.com/cleanlab/cleanlab) — Finds and reports data issues that hurt ML training. · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Python package and project manager used to run the tests. · area: build-tooling

## Worth learning next

- Simulation-based agent tests in a Node.js stack: a user-simulator model, a judge prompt with criteria, and Vitest or Jest as the runner.
- Graph-based memory versus plain RAG for agents that must relate facts across conversations.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/test-agents-using-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be22f68b0132de)
