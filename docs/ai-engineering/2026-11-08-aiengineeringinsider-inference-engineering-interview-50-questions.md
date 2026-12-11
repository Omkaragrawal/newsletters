---
title: "You should never walk into an Inference Engineering interview without knowing these 50 questions"
source: "AI Engineering Insider"
date: 2026-11-08
topic: ai-engineering
tags: [inference, interview-prep, kv-cache, gpu, llm-serving]
link: "https://aiengineeringinsider.substack.com/p/you-should-never-walk-into-an-inference"
---

## Summary
Inference engineering is the work of turning a trained model into a fast, cheap and reliable service. The authors read 20 job postings from 16 companies and gathered candidate interview reports, then published 50 of their 112 questions across 14 categories, each tagged as candidate-reported, vendor-attributed or practice. The questions are free in the post; answers sit in a paid guide. The most common skills in postings were Python, CUDA, PyTorch and vLLM, followed by TensorRT-LLM, Kubernetes and C++.

## Key takeaways
- The KV cache is treated as the scarce resource: expect questions on its size, paging (PagedAttention), sharing and what to do when memory runs out in long conversations.
- Batching design dominates reported system design prompts: synchronous batching on one GPU, continuous-batching schedulers, and avoiding head-of-line blocking with mixed prompt lengths.
- Core concepts to explain cleanly: why decoding is memory-bound, prefill vs decode, TTFT/TPOT/throughput trade-offs, and prefill/decode disaggregation.
- Distributed inference questions cover tensor vs pipeline parallelism, all-reduce patterns and interconnects (NVLink, PCIe, InfiniBand).
- Production questions include weight distribution to worker fleets, tail-latency endpoints, multi-model routing and even debugging a Kubernetes pod stuck in Pending.
- Senior postings describe outcomes ("raise throughput per GPU") rather than tool lists, so prepare stories with numbers.

## Worth learning next
- Design an LLM inference API with dynamic batching, backpressure and autoscaling on Kubernetes, as a backend system design exercise.
- Read how vLLM's PagedAttention and continuous batching work, then compare with a simple request queue you would build in Node.js.
