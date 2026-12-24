---
title: "Build Agents That Never Forget"
source: "Daily Dose of Data Science"
date: 2026-02-10
topic: ai-engineering
tags: [agent-memory, knowledge-graph, vector-search, fine-tuning, reinforcement-learning]
link: "https://blog.dailydoseofds.com/p/build-agents-that-never-forget"
gmail_thread: "19c48888cd83d9d6"
---

## Summary

The main piece argues that a vector database is not memory: embeddings find semantically similar statements but cannot tell which one is current, so an agent that heard "I love steak" and later "I went vegetarian" may recommend a steakhouse. It lays out short-term (session) and long-term memory, with semantic, episodic and procedural types, then shows the pieces you end up building (fact extraction, conflict detection, temporal weighting) before presenting Cognee, an open-source framework that combines vector, graph and relational stores. A second section covers TinyLoRA, a paper that fine-tunes an 8B model for math reasoning with as few as 13 trainable parameters.

## Key takeaways

- Similarity is not truth: retrieval must know that a newer fact supersedes an older one, so long-term memory needs conflict detection and explicit current vs historical markers, not just embeddings.
- Dumping huge histories into the prompt is the wrong fix: it costs tokens, adds 10 to 15 seconds of latency, and models ignore facts buried mid-context and new instructions buried in long chats.
- A workable memory design has session memory, long-term fact storage, conflict resolution and recency-biased retrieval; Cognee packages this as add, cognify (build a knowledge graph), memify (reweight and prune by usage) and search.
- TinyLoRA projects a tiny shared vector into weight updates across all layers; 13 parameters (26 bytes) took GSM8K from 76% to 91%, but only with RL. SFT at the same size reached 83% and needed 100x to 1000x more parameters to match.
- Reading of the result: RL nudges the model to use reasoning it already has rather than teaching new knowledge, and larger models need fewer parameters to reach peak performance.

## Links

- [Learning to Reason in 13 Parameters (TinyLoRA, arXiv 2602.04118)](https://arxiv.org/abs/2602.04118) — The Meta FAIR, Cornell and CMU paper behind TinyLoRA, comparing extreme low-rank updates under RL and SFT. (not read: fetch limit)

## Packages and tools

- [Cognee](https://github.com/topoteretes/cognee) — Open-source agent memory layer combining vector search, a knowledge graph and a relational store, with usage-weighted edges and temporal retrieval. · area: ai-llm

## Worth learning next

- Temporal knowledge graphs for agent memory (valid-from and superseded-by edges) versus plain vector stores.
- LoRA, LoRA-XS and why RL fine-tuning needs far fewer parameters than SFT.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-agents-that-never-forget
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c48888cd83d9d6)
