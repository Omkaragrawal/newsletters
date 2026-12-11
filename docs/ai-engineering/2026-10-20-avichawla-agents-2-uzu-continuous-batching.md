---
title: "Agents 2.0 is here!"
source: "Daily Dose of Data Science"
date: 2026-10-20
topic: ai-engineering
tags: [llm-inference, speculative-decoding, continuous-batching, memory-bandwidth, multi-agent, local-llms]
link: "https://blog.dailydoseofds.com/p/agents-20-is-here"
---

## Summary

A three-part issue. First, a benchmark of local inference engines on a base M5 MacBook Pro running Qwen3.5 9B (llama.cpp 22 tok/s, MLX 25.1 tok/s, Uzu 92.1 tok/s) explains why ordinary decoding is capped by memory bandwidth and how tree-based speculative decoding gets past that cap. Second, a partner segment shows Switch, a self-hosted open-source layer that puts agents from different providers and humans into shared chat rooms, using a Manager agent to run two incident investigations in parallel. Third, a visual explanation of continuous batching shows why it beats static batching when output lengths vary.

## Key takeaways

- Local decoding is memory-bound: each token streams about 5.2 GB of weights, and 153 GB/s of bandwidth gives a ceiling of about 29 tok/s however fast the GPU computes.
- Speculative decoding drafts several tokens and has the full model verify them in one pass; Uzu drafts up to 16 positions, verifies candidate sequences as a tree and averaged 7.5 accepted tokens per pass.
- The large model still decides the final output, so speculative decoding speeds things up without changing quality.
- A provider-neutral coordination layer (rooms, roles, a Manager that carries context between agents) avoids locking multi-agent workflows to one vendor's stack.
- Static batching holds every slot until the longest request finishes, wasting the full weight read on mostly empty batches.
- Continuous batching re-schedules after every forward pass, so finished requests leave and queued ones join at once; the gain grows with output-length variance (Anyscale measured up to 23x over naive Hugging Face serving).
- vLLM, SGLang, TGI and TensorRT-LLM ("in-flight batching") all use continuous batching by default.

## Worth learning next

- Running vLLM in Docker or Kubernetes and measuring throughput under mixed output lengths
- How KV-cache pressure and preemption work in a continuous-batching scheduler
