---
title: "The life of one request inside vLLM"
source: "Daily Dose of Data Science"
date: 2026-12-11
topic: ai-engineering
tags: [vllm, llm-inference, continuous-batching, kv-cache, observability]
link: "https://blog.dailydoseofds.com/p/the-life-of-one-request-inside-vllm"
---

## Summary

Follows a single chat request through vLLM: chat-template formatting and tokenisation in the API server, scheduling in the engine core, prefill and decode on the GPU worker, and streaming back over server-sent events. It explains continuous batching, chunked prefill and preemption, and how to diagnose slow first tokens versus gaps in a stream. It closes with a 10-week checklist for running LLMs in production.

## Key takeaways

- The API server applies the chat template and tokenises; the engine core (talking over ZeroMQ) schedules; the GPU worker runs a shared batch using weights loaded once.
- An HTTP request is not being processed until the scheduler grants both a slot in the per-step token budget and KV-cache space.
- Chunked prefill lets a long prompt advance over several steps alongside decoding requests, but large chunks can delay the next token for streams already in progress.
- Continuous batching swaps finished requests out and waiting ones in between steps instead of waiting for a whole batch to finish.
- When KV-cache runs short, vLLM preempts a request, frees its cache and later recomputes it, which shows up as a pause in the client stream.
- Measure TTFT and inter-token latency separately; use vLLM `/metrics` (queue time, prefill time, waiting requests) to split queueing from prompt cost, and check proxy buffering. One stream event may contain several tokens.
- Load test with mixed prompt and answer lengths, report p50/p95/p99, and autoscale on queue depth.

## Worth learning next

- Proxying SSE token streams through a Node.js API without buffering (and NGINX `proxy_buffering off`).
- Prometheus and Grafana dashboards for TTFT, inter-token latency and queue depth.
