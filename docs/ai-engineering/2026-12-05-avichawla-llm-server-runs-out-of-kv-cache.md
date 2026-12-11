---
title: "What happens when an LLM server runs out of KV cache memory?"
source: "Daily Dose of Data Science"
date: 2026-12-05
topic: ai-engineering
tags: [llm-inference, kv-cache, latency, context-engineering]
link: "https://blog.dailydoseofds.com/p/what-happens-when-an-llm-server-runs"
---

## Summary

Explains how LLM serving engines behave under KV cache memory pressure: queueing new requests, evicting reusable prefix cache, preempting running requests, offloading to CPU or quantising the cache, and how each shows up as user-visible latency. The issue also covers a "context assembler" step that filters, de-duplicates and labels retrieved facts before they enter a prompt, and four agent deployment patterns.

## Key takeaways

- Pressure shows up two ways: longer time-to-first-token (new requests queued) or pauses mid-stream (running requests preempted).
- Reserving cache for a request's full max output avoids later pressure but wastes capacity; allocating on demand packs more requests but risks preemption.
- Prefix caching keeps KV data for shared prompts (like a common system prompt) after a request finishes; it can be overwritten without hurting active requests, at the cost of recompute later.
- Preemption with recomputation rebuilds a paused request's cache from its prompt plus generated tokens; repeated preemptions keep the server busy but make latency unacceptable. CPU offloading and KV cache quantisation are alternatives that need engine support and testing.
- Measure time-to-first-token and in-stream pauses separately; if pauses track preemptions, lower max concurrency and find the limit with realistic prompt and output lengths.
- Context assembly: drop superseded, deleted or not-yet-valid records, dedupe, give current facts precedence, label older material as history or quoted evidence, enforce a token budget, and log what the model received for later debugging.
- Agent deployment patterns: batch (throughput), stream (continuous pipelines), real-time API (low latency behind a load balancer), edge (on-device, privacy/offline).

## Worth learning next

- vLLM scheduler settings (max sequences, PagedAttention) and how they affect TTFT.
- Prompt structure that maximises prefix-cache hits in hosted LLM APIs.
- Building a context assembler with provenance and validity windows for a RAG service.
