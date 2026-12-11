---
title: "The Sequence Radar - Issue #958: Last Week in AI: Cheap Intelligence, Expensive Ambitions"
source: "TheSequence"
date: 2026-10-25
topic: ai-engineering
tags: [digest, llm-inference, rag, formal-verification, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-958-last"
---

## Summary

The weekly radar's editorial argues that cheaper inference is being used to justify ever larger infrastructure spending, using DeepSeek's open-sourced inference framework, NVIDIA's modular AI factory design and large AI capital spending reported by Meta and SpaceX. The research section summarises papers on self-improving coding agents, RAG pipeline composition, low-resource language coding benchmarks and LLM-written formal proofs. Tool releases include DeepSeek's DeepInfer, NVIDIA Run:ai going open source and Google Cloud's microVM service for agents. The rest is funding and earnings news.

## Key takeaways

- DeepInfer, released under Apache 2.0, uses speculative decoding, expert parallelism for mixture-of-experts models and scheduling overlapped with compute; operators still need their own caching and load balancing for a full service.
- An IBM and Weizmann study of 450 RAG configurations found retrieval gains do not add up (47% predicted, 17% realised), faithfulness gains roughly do, and the best pipeline on small corpora fell 13.7% behind at 200K documents.
- Jointly optimising an agent's harness and its policy model beat optimising either alone on coding benchmarks.
- Anthropic and Theorem used Claude to write machine-checked proofs that 239 entry points in 123 fuzzed open-source libraries never crash on bounded inputs, while noting the proofs rely on stated assumptions.
- NVIDIA open-sourced Run:ai, its Kubernetes GPU scheduler with fair-share scheduling and fractional GPU allocation.
- Google Cloud announced a hardware-isolated microVM service for running agents, with an open-source runtime for GKE.

## Worth learning next

- GPU scheduling and fractional GPU allocation on Kubernetes
- Evaluating RAG pipeline changes at production corpus size instead of small test sets
- MicroVM isolation (Firecracker-style) for running agent tool code
