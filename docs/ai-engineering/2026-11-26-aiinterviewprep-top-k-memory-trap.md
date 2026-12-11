---
title: "AI Agent Engineering Interview #54 - The Top-K Memory Trap"
source: "AI Interview Prep"
date: 2026-11-26
topic: ai-engineering
tags: [agent-memory, rag, reranking, evals, context-engineering]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-54"
---

## Summary

An interview-style scenario: raising agent memory retrieval from top-5 to top-50 increases recall but lowers answer accuracy, and the team wants a better embedding model. The issue explains why that is the wrong fix, since the bottleneck has moved from the retriever to the reader (the LLM), and shows what to measure and change instead.

## Key takeaways

- Recall up plus accuracy down means the right memory is already in context and the model can't use it.
- Large k hurts through context dilution, near-duplicate stale facts ("Tuesday" vs "moved to Thursday") and lost-in-the-middle positioning.
- A stronger embedder can make it worse by pulling in harder distractors.
- Separate retrieval misses (right memory never reached context) from utilization misses (it was there, answer still wrong); track accuracy conditional on correct retrieval and plot accuracy against k to find the knee.
- Fixes: retrieve wide then rerank narrow with a cross-encoder (50 to 5), rank on recency and importance as well as similarity, merge outdated facts at write time, or let the agent page through memory with tools.

## Worth learning next

- Adding a cross-encoder reranking step to a RAG pipeline and measuring it with an eval set.
- Memory write-time consolidation strategies for long-running agents.
