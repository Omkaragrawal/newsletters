---
title: "Inference engineering for software engineers"
source: "The Pragmatic Engineer"
date: 2026-11-17
topic: ai-engineering
tags: [llm-inference, open-models, latency, kv-cache, llm-gateway, cost-optimization]
link: "https://newsletter.pragmaticengineer.com/p/inference-engineering-for-software-engineers"
gmail_thread: "1a1ea4f511f6d77c"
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

## Links

- [Revolut at AI Engineer NYC 2026](https://ai.engineer/nyc/2026/talks/revolut) — Revolut's talk on making self-hosted open-weight GLM the default coding model for about 2,000 engineers, which cut its AI coding bill by roughly 90%; it covers tuning a fixed GPU fleet for fast first responses, routing image work to a separate model and using sandbox rules and logs for oversight in a regulated bank.
- [Ember-1](https://fireworks.ai/blog/ember-1) — Fireworks' post on Ember-1, a model post-trained on Kimi K3 to cut needless reasoning, using about 40% fewer tokens at similar quality; it is a research preview on Fireworks serverless, with training help offered for custom token-efficient models.
- [OpenAI status](https://status.openai.com/) — OpenAI's API status page, the source for its cited uptime of about 99.97% (summary from the article)
- [Claude status](https://status.claude.com/) — Anthropic's status page, the source for its self-reported uptime of about 99.5% (summary from the article)
- [AWS Health Dashboard](https://health.aws.amazon.com/health/status) — AWS service status, cited as an example of a provider that meets four-nines uptime (summary from the article)
- [Model quantization: concepts, methods and why it matters](https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/) — NVIDIA's explainer on storing model weights at lower numerical precision to cut memory and cost, which providers may do silently (summary from the article)
- [Temperature](https://aiwiki.ai/wiki/temperature) — Wiki entry on the sampling setting that controls how random a model's output is (summary from the article)
- [Artificial Analysis](https://artificialanalysis.ai/) — Independent benchmarking site that compares models and providers on quality, speed and cost per task (summary from the article)
- [Kimi K3 cost per task (Artificial Analysis)](https://artificialanalysis.ai/models/kimi-k3#price-cost) — The chart source comparing what Kimi K3 costs per task against other models (summary from the article)
- [Kimi K3 provider endpoint accuracy (Artificial Analysis)](https://artificialanalysis.ai/models/kimi-k3/providers#endpoint-accuracy-tabs) — Shows that the same open model scores differently depending on which inference provider serves it (summary from the article)
- [Confidence interval](https://en.wikipedia.org/wiki/Confidence_interval) — Wikipedia background for the 95% confidence intervals on endpoint accuracy measurements (summary from the article)
- [OpenCode data](https://opencode.ai/data/) — OpenCode's usage data, one source for which open models engineering teams actually use (summary from the article)
- [OpenRouter rankings](https://openrouter.ai/rankings#top-models) — OpenRouter's model usage rankings, another source for popular open models (summary from the article)
- [Measuring latency and throughput (Baseten inference engineering book)](https://www.baseten.co/inference-engineering/book/01-prerequisites/measuring-latency-and-throughput) — A chapter of Baseten's inference engineering book on time-to-first-token, latency distributions and throughput, the source of the TTFT illustration (summary from the article)
- [Connection pool](https://en.wikipedia.org/wiki/Connection_pool) — Wikipedia entry on reusing connections, suggested as a client-side fix for better p95 latency (summary from the article)
- [OpenAI completions API reference](https://developers.openai.com/api/reference/resources/completions) — API reference showing usage metadata that reports how much of a prompt hit the cache (summary from the article)

## Packages and tools

- [Modal](https://modal.com/) — Serverless GPU and inference platform that leans on open-source serving tools and upstreams its optimisations · area: devops-infra
- [Fireworks AI](https://fireworks.ai/) — Inference provider focused on specialised workloads, dedicated deployments and fine-tuning · area: ai-llm
- [Baseten](https://www.baseten.co/) — Inference platform adding agent layers such as sandboxes and governance on top of model serving · area: ai-llm
- [Artificial Analysis](https://artificialanalysis.ai/) — Benchmarks for model and provider quality, speed and cost · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Unified API and router across many model providers · area: ai-llm
- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent that publishes model usage data · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, mentioned as a common LLM workload · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, mentioned alongside Claude Code · area: ai-llm

## Worth learning next

- Build an LLM gateway in Node.js with provider fallback, per-request latency metrics and cache-hit logging.
- Learn KV-cache sizing and speculative decoding basics before evaluating dedicated GPU deployments.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/inference-engineering-for-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ea4f511f6d77c)
