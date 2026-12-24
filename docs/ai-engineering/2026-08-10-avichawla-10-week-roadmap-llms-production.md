---
title: "A 10-week Roadmap to Run LLMs in Production"
source: "Daily Dose of Data Science"
date: 2026-08-10
topic: ai-engineering
tags: [inference-serving, agent-design, vllm, llm-observability, mlops]
link: "https://blog.dailydoseofds.com/p/a-10-week-roadmap-to-run-llms-in"
gmail_thread: "19fe82d57ae51189"
---

## Summary

Three short pieces. First, ReAct vs Plan-and-Act agents, using the Plan-and-Act paper's web-navigation results to show why a separate planner and executor beats one growing loop, but only when the planner is trained well and replans. Second, a checklist and an open 10-week, 50-session plan for learning LLM inference in production by building, instrumenting, load testing and benchmarking one service. Third, the four phases of ML modelling, from heuristics to complex models.

## Key takeaways

- In ReAct, every failed step stays in the prompt and competes with the goal; Plan-and-Act splits a planner (high-level steps) from an executor (one grounded action) and strips stale page HTML so the executor's context doesn't grow.
- Plan steps should be one unit of work and carry concrete values ("input New York as the arrival city", not "input the arrival city"); "analyse the results" is not a step.
- A bad planner is worse than none: on WebArena-Lite a planner-free executor scored 36.97%, a naively fine-tuned planner dropped it to 20.60%, a properly trained one reached 43.63%, and replanning after each action reached 53.94%, at the cost of one planner call per step.
- For inference work: decode is memory-bound (learn the roofline model), build observability first (TTFT, inter-token latency, throughput, queue depth), load test at 1000+ concurrent requests and report p50/p95/p99, never the mean.
- Inference levers to learn in order: prefix caching, continuous batching and chunked prefill, quantisation (FP8, INT4, AWQ, GPTQ), speculative decoding, KV-cache eviction, disaggregated prefill/decode, and Kubernetes autoscaling on queue depth.
- In ML, start with a heuristic baseline, then the simplest model, then tune it (features, hyperparameters, data); move to deep models only on evidence, and each phase's best model is the next phase's baseline.

## Links

- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks (arXiv)](https://arxiv.org/abs/2503.09572) — The paper behind the ReAct comparison, with planner/executor split, synthetic plan training and dynamic replanning on WebArena-Lite. (not read: fetch limit)
- [time-to-first-token (GitHub)](https://github.com/patchy631/time-to-first-token) — The open 10-week, 50-session curriculum for serving LLMs in production, built around one inference service you deploy, load test and benchmark. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference server with paged attention · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Fast serving framework for LLMs with its own scheduler and prefix caching · area: ai-llm
- [Prometheus](https://prometheus.io) — Metrics store for inference dashboards · area: observability
- [Grafana](https://grafana.com) — Dashboards for TTFT, latency and queue depth · area: observability

## Worth learning next

- Load test an LLM endpoint with k6 or Locust and report p50/p95/p99 TTFT.
- Autoscaling inference pods on Kubernetes by queue depth (KEDA) instead of CPU.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-10-week-roadmap-to-run-llms-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fe82d57ae51189)
