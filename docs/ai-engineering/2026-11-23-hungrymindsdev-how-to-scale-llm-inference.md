---
title: "How to Scale LLM Inference"
source: "Hungry Minds"
date: 2026-11-23
topic: ai-engineering
tags: [llm-inference, batching, kv-cache, javascript, digest]
link: "https://hungrymindsdev.substack.com/p/how-to-scale-llm-inference"
---

## Summary

A weekly digest led by a summary of a guide on high-performance LLM inference: throughput versus latency, batching, continuous batching and prefix caching. The rest of the issue links engineering reads worth knowing about, including Slack's move to a cellular architecture, Zerodha's SQLite-backed blob store, deterministic simulation testing, Yelp moving Cassandra between Kubernetes clusters by moving disks, and GPU inference on AWS Lambda. The weekly coding tip is about `Promise.allSettled()`.

## Key takeaways

- Throughput (total work done) and latency (what one user waits for) are different targets; optimising one does not optimise the other.
- Batching spreads the cost of reading model weights across sequences, but each sequence needs its own KV cache, so big batches and long conversations compete for GPU memory.
- Continuous batching re-plans between decode steps: finished requests leave, waiting ones join if there is room for their prefill and KV cache.
- Prefix caching reuses cached keys/values for shared prompt prefixes (system prompt, repeated document); it only helps when prefixes match exactly and cache space allows.
- Node tip: use `Promise.allSettled()` for independent calls so one failure does not lose the other results, check HTTP status yourself (`fetch` does not reject on 404/500), and add a timeout.
- Other pointers: cell-based architecture limits the blast radius of AZ failures; load tests must match the real key-skew mix, which can hurt lock-heavy systems while helping caches.

## Worth learning next

- vLLM-style continuous batching and paged KV cache, and how they affect the latency of an LLM-backed API.
- Cellular architecture for blast-radius isolation on AWS.
- Deterministic simulation testing for distributed backends.
