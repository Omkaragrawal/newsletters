---
title: "Inference engineering for software engineers"
source: "The Pragmatic Engineer"
date: 2026-11-17
topic: ai-engineering
tags: [llm-inference, open-models, latency, kv-cache, llm-gateway, cost-optimization]
link: "https://newsletter.pragmaticengineer.com/p/inference-engineering-for-software-engineers"
---

## Summary

A deep dive, based on conversations with Modal, Fireworks and Baseten, on moving LLM workloads from frontier-lab APIs to open models hosted by inference providers. It covers why teams switch (cost, latency control, fine-tuning), how to choose a model and provider with private evals, the typical path from multi-tenant APIs to dedicated GPUs, and the latency and caching problems that appear along the way. The email is truncated before the dedicated-GPU and speculative decoding sections.

## Key takeaways

- Companies cut per-token costs 50-90% by moving to open models; LLM routers send simpler requests to cheaper models behind OpenAI/Anthropic-compatible endpoints.
- Compare models per task, not per token, since models use different token counts; private evals on your own traffic beat public benchmarks.
- The same open model can differ across providers (context caps, quantization, default temperature); endpoint accuracy indexes range roughly 93-102%.
- Frontier APIs advertise roughly 99.2-99.97% uptime, below cloud four-nines, so critical paths need an LLM gateway with provider fallback.
- TTFT has a long tail: track p95/p99, distinguish provider-side inference time from client-side latency, and use connection pooling on the client.
- TTFT variance comes from noisy neighbours, cold starts when replicas scale, and cold KV caches; providers try to keep requests sticky to a replica.
- Stateless chat-completions APIs push caching onto providers; monitor prompt-cache hit metrics in responses and structure prompts to reuse prefixes.

## Worth learning next

- Build an LLM gateway in Node.js with provider fallback, per-request latency metrics and cache-hit logging.
- Learn KV-cache sizing and speculative decoding basics before evaluating dedicated GPU deployments.
