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
- [OpenAI status](https://status.openai.com/) — OpenAI's public status page showing current incidents and uptime for its API, ChatGPT, Codex and other services, with the API listed at about 99.97 percent.
- [Claude status](https://status.claude.com/) — Anthropic's status page for claude.ai, the Claude API and Claude Code, with live component status, a history of recent incidents and options to subscribe to alerts.
- [AWS Health Dashboard](https://health.aws.amazon.com/health/status) — AWS's public status page, showing the current health of each AWS service and region, with a link to a personalised view for your own account.
- [Model quantization: concepts, methods and why it matters](https://developer.nvidia.com/blog/model-quantization-concepts-methods-and-why-it-matters/) — Part one of NVIDIA's series on quantization, explaining how lower precision for weights, activations and KV caches cuts memory and speeds inference, with symmetric versus affine schemes, scaling granularity, methods like AWQ, GPTQ and SmoothQuant, and post-training versus quantization-aware training.
- [Temperature](https://aiwiki.ai/wiki/temperature) — An AI Wiki article on temperature, the setting that scales logits before softmax: 0 is near-deterministic, below 1 sharpens and above 1 flattens the distribution, with typical values by task and a comparison with top-p and top-k.
- [Artificial Analysis](https://artificialanalysis.ai/) — Homepage of Artificial Analysis, which independently benchmarks AI models and API providers on quality, price, time per task and latency, with leaderboards across language, image, video and speech models.
- [Kimi K3 cost per task (Artificial Analysis)](https://artificialanalysis.ai/models/kimi-k3#price-cost) — Artificial Analysis profile of the open-weights Kimi K3 model, with its Intelligence Index score, per-token prices and cost and speed per task compared with other models; the page now marks it deprecated in favour of K3.1 Pro.
- [Kimi K3 provider endpoint accuracy (Artificial Analysis)](https://artificialanalysis.ai/models/kimi-k3/providers#endpoint-accuracy-tabs) — Artificial Analysis comparison of the API providers serving Kimi K3 on speed, price, latency, error rate, caching and endpoint accuracy, showing that the same open model performs differently depending on who hosts it.
- [Confidence interval](https://en.wikipedia.org/wiki/Confidence_interval) — Wikipedia's explanation of confidence intervals: a range of plausible values for an unknown parameter, what a 95 percent level really means over repeated samples, how intervals are computed and common misreadings.
- [OpenCode data](https://opencode.ai/data/) — OpenCode's data page tracking which AI models get the most use on its platform, with token volumes, unique users, costs, cache ratios and market share by model author.
- [OpenRouter rankings](https://openrouter.ai/rankings#top-models) — OpenRouter's live leaderboard ranking models by tokens processed through its API over the day, week and month, with trending models, market share by author and open versus closed splits; it measures usage, not quality.
- [Measuring latency and throughput (Baseten inference engineering book)](https://www.baseten.co/inference-engineering/book/01-prerequisites/measuring-latency-and-throughput) — A chapter of Philip Kiely's Inference Engineering book that defines time to first token, inter-token latency and throughput, argues for tracking P50, P90 and P99 percentiles rather than averages, and separates inference-only from end-to-end timing.
- [Connection pool](https://en.wikipedia.org/wiki/Connection_pool) — Wikipedia's article on connection pooling, which reuses open database connections to avoid the cost of reconnecting, with the factors that affect pool efficiency and the risk of oversized pools.
- [OpenAI completions API reference](https://developers.openai.com/api/reference/resources/completions) — OpenAI's API reference for the legacy Completions endpoint, documenting the request and the response object with choices, logprobs and token usage statistics.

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
