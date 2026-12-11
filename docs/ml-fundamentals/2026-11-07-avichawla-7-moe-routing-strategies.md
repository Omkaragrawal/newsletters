---
title: "7 MoE routing strategies in production, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-07
topic: ml-fundamentals
tags: [mixture-of-experts, inference, load-balancing, llm-inference]
link: "https://blog.dailydoseofds.com/p/7-moe-routing-strategies-in-production"
---

## Summary

Explains why routing every token to its highest-scoring experts can make a Mixture-of-Experts model slower: popular experts get overloaded, others sit idle, capacity limits drop assignments, and cross-GPU communication eats the savings. It walks through seven routing designs and the trade-off each makes between expert quality and even load, noting which come from training or vision research and need care in autoregressive decoding. It closes with an inference-serving learning checklist (roofline, vLLM/SGLang schedulers, PagedAttention, TTFT and inter-token latency, p99 load testing).

## Key takeaways

- Token-choice (top-k per token) fixes experts per token but not work per expert; training-time balancing losses do not guarantee balanced serving batches.
- Expert-choice: each expert picks its top tokens within capacity, so expert load is even but some tokens get two experts and some none; awkward for autoregressive generation and small batches.
- Dynamic routing adds experts until cumulative router probability passes a threshold; router confidence is not the same as token difficulty, so measure quality and runtime.
- Balanced assignment (e.g. BASE Layers) solves a global matching under load constraints at extra compute cost; hash routing uses a fixed mapping with no learned gate but frequent tokens can still concentrate load.
- Soft MoE mixes tokens into slots (from vision; breaks causality for decoders); group-limited routing restricts tokens to expert groups mapped to hardware, e.g. DeepSeek-V3 sends each token to at most 4 nodes.
- When profiling MoE serving, separate routing, token movement, expert compute and combine; even token distribution does not guarantee low latency.
- Serving checklist highlights: decode is memory-bound, track TTFT/ITL/queue depth with Prometheus and Grafana, report p50/p95/p99, use queue depth as a Kubernetes autoscaling signal, and build a cost/latency/quality model router.

## Worth learning next

- Expert parallelism and all-to-all communication costs in vLLM or SGLang.
- Autoscaling LLM inference on Kubernetes using queue depth via KEDA.
