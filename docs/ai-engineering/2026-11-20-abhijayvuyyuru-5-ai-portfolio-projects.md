---
title: "5 AI Projects That Will Get You Hired [Complete Guide With Resources]"
source: "Abhijay's AI Action Letter"
date: 2026-11-20
topic: ai-engineering
tags: [rag, agents, evals, agent-memory, portfolio]
link: "https://abhijayvuyyuru.substack.com/p/5-ai-projects-that-will-get-you-hired"
---

## Summary

Five portfolio project ideas for showing AI engineering skill without professional AI experience, each with a stack, a build order and a concrete "finish line" that proves the decisions behind the project rather than a polished chat UI. The emphasis throughout is on inspectable evidence: permission tests, retrieval checks, traces, memory lifecycle and regression evals.

## Key takeaways

- Enterprise agent with real permissions: enforce access in the tools and data layer under the identity the tool runs as, not via a "don't reveal" prompt; demo the same question under two identities with the tool trace. MCP connects tools but does not make them safe.
- Document assistant (RAG): get retrieval right before generation, show sources beside answers, handle "not enough information"; write 30 questions up front (10 unanswerable), evaluate retrieval separately from answers, compare two chunking strategies.
- Multi-agent workflow: structured handoffs carrying sources and open questions, a reviewer with at most two revision rounds, and an honest comparison against a single-agent baseline on errors, time and cost.
- Memory assistant: decide what becomes a durable preference, support correction and deletion, and test that users cannot read each other's memories.
- Eval pipeline: a fixed test set (e.g. 40 cases including missing info and tool failures), deterministic checks first, an LLM judge only where needed and spot-checked; introduce a deliberate regression and show it caught against a saved baseline.
- A good README states the user problem, architecture, setup, real results, limitations and one design trade-off; never invent metrics.

## Worth learning next

- Building the RAG and eval projects in Node.js/TypeScript to fit a backend portfolio.
- Per-user authorization for MCP tools in an agent backend.
