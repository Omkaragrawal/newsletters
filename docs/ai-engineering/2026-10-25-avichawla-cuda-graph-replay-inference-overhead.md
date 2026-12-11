---
title: "How CUDA Graph Replay Cuts Inference Overhead"
source: "Daily Dose of Data Science"
date: 2026-10-25
topic: ai-engineering
tags: [gpu, llm-inference, inference-latency, graphrag, agentic-rag]
link: "https://blog.dailydoseofds.com/p/how-cuda-graph-replay-cuts-inference"
---

## Summary

The main piece explains why a GPU can sit idle during LLM decoding: each forward pass is many short kernels, and the CPU submits them one at a time through the framework, CUDA runtime and driver. A CUDA Graph is a saved execution plan of operations, arguments and dependencies, captured once after a warm-up and then replayed with a single launch call on new input data. The arithmetic stays the same; the saving comes from removing per-kernel launch overhead, which suits the repetitive decode loop. A second section compares standard RAG, Graph RAG and agentic RAG by query type. The issue opens with a sponsored open-source tool item.

## Key takeaways

- Launch overhead shows up in a profiler as small gaps between GPU kernels; it matters most when kernels are short and the path repeats.
- The process is warm-up (allocate buffers, fix shapes and addresses), capture (record the launch sequence, not the output) and replay (copy new inputs into the same buffers, launch once).
- Replay reruns the kernels on new data; it does not return cached results.
- Graphs need compatible shapes, control flow and memory addresses, so servers capture several graphs for common batch sizes and pad or fall back for the rest, at a cost in memory and startup time.
- Vector search can miss the middle fact in a multi-hop chain because it shares no words with the query; a knowledge graph traversal can find the whole path.
- Match the architecture to the query: single-hop lookups to standard RAG, multi-hop relationships to Graph RAG, dynamic multi-source tool use to agentic RAG.

## Worth learning next

- CUDA graph capture settings and batch-size buckets in vLLM
- Reading GPU profiler timelines to spot launch-bound workloads
- Building a small knowledge graph over service dependencies for multi-hop questions
