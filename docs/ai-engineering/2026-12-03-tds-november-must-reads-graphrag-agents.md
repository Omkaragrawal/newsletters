---
title: "November Must-Reads: GraphRAG, Codebases, and Agents"
source: "Towards Data Science (The Variable)"
date: 2026-12-03
topic: ai-engineering
tags: [ai-agents, graphrag, observability, multi-agent]
link: ""
---

## Summary

The Variable's monthly recap of Towards Data Science's most-read November articles, dominated by agents and agentic workflows. Highlights cover agentic GraphRAG patterns, keeping up with code written by coding agents, a first multi-tool agent in Python, agent memory, monitoring agents in production and multi-agent architectures.

## Key takeaways

- Static GraphRAG can flood a model with thousands of irrelevant nodes; agentic GraphRAG has the agent navigate the knowledge graph step by step instead of dumping it into the prompt at the end.
- With agents writing much of the code, understanding becomes the scarce resource; feature memos and agent-assisted PR reviews help teams keep up.
- A simple multi-tool agent should pick its next tool itself but have a hard turn limit (an eight-turn circuit breaker) as a safeguard.
- Data from 100+ production agents: quality and token alerts were early signals for 38% of agents, errors for about 1%, so agent monitoring should start with quality, cost and latency rather than error rates.
- Multi-agent systems built with the OpenAI Agents SDK reuse the same building blocks across fan-out, pipeline, hierarchy and swarm patterns.
- Keep a test agent separate from the coding agent so a green test suite still means something.

## Worth learning next

- Add quality, token-cost and latency metrics to any LLM agent you run, alongside error rates.
- Try a graph-navigating retrieval agent over a small knowledge graph to compare against plain vector RAG.
