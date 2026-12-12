---
title: "The life of one request inside vLLM"
source: "Daily Dose of Data Science"
date: 2026-12-11
topic: ai-engineering
tags: [vllm, llm-inference, continuous-batching, kv-cache, observability]
link: "https://blog.dailydoseofds.com/p/the-life-of-one-request-inside-vllm"
gmail_thread: "1a261dfe5d02e619"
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

## Links

- [NeuDecide](https://github.com/neuphonic/neudecide) — Apache-2.0 model from Neuphonic that takes audio plus tool definitions and returns the matching tool call without a transcription step; about 43 MB, runs offline, beats larger speech-recognition cascades on the SLURP benchmark, but is English-only and can fire on background noise.
- [time-to-first-token](https://github.com/patchy631/time-to-first-token) — Creative Commons roadmap of 50 half-hour sessions over 10 weeks on LLM inference serving: curated reading plus hands-on builds on vLLM and SGLang, load testing, quantization, speculative decoding, disaggregated serving and cost-aware routing, all feeding one benchmarked service.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose API server, engine core and GPU worker the issue walks through; exposes queue time, prefill time and waiting-request metrics on `/metrics`. · area: ai-llm
- [ZeroMQ](https://zeromq.org/) — Messaging library vLLM uses between the API server process and the engine core. · area: messaging-queues
- [SGLang](https://github.com/sgl-project/sglang) — Alternative LLM serving engine the roadmap says to deploy and study alongside vLLM. · area: ai-llm
- [Prometheus](https://prometheus.io/) — Metrics system recommended for scraping inference metrics. · area: observability
- [Grafana](https://grafana.com/) — Dashboards for TTFT, inter-token latency, throughput and queue depth. · area: observability
- [Kubernetes](https://kubernetes.io/) — Orchestrator for AI workloads, with autoscaling on queue depth suggested in the roadmap. · area: devops-infra
- [NeuDecide](https://github.com/neuphonic/neudecide) — 55M-parameter on-device audio model from Neuphonic that maps speech plus a JSON tool list straight to a function call, about 43 MB, with no transcript step. · area: ai-llm

## Worth learning next

- Proxying SSE token streams through a Node.js API without buffering (and NGINX `proxy_buffering off`).
- Prometheus and Grafana dashboards for TTFT, inter-token latency and queue depth.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-life-of-one-request-inside-vllm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a261dfe5d02e619)
