---
title: "Prefix-Aware LLM Routing, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-10-30
topic: ai-engineering
tags: [llm-routing, prefix-caching, kv-cache, vllm, load-balancing, llm-inference]
link: "https://blog.dailydoseofds.com/p/prefix-aware-llm-routing-clearly"
gmail_thread: "1a18966d21227a07"
---

## Summary

When LLM serving scales out, each replica keeps its own KV cache, so a cache-blind router often sends a follow-up turn to a GPU that must recompute the whole shared prefix. The issue explains how prefix-aware routers (llm-d, NVIDIA Dynamo) hash prompts block by block, keep a small block-to-worker index updated by KV events, and weigh cache hits against load. In llm-d's benchmark, precise prefix-aware routing cut p90 time to first token from 92.6s (random) to 0.54s and roughly doubled throughput. It also covers why LLM inference differs from regular ML inference, and an RLVR text-to-SQL example where the verifier has to encode correctness.

## Key takeaways

- vLLM caches KV in 16-token blocks; each block's hash chains its parent's hash, so a matching block hash implies the whole prefix before it matched.
- The router stores only hashes, not tensors: about 339 KB of index for a 365 GB KV pool in llm-d's DeepSeek-R1 example.
- Workers publish block-created/evicted events (over ZMQ in llm-d) so routing is precise rather than guessed from routing history (approximate: 31.1s p90 vs precise 0.54s).
- Pure load-aware routing did no better than random (94.9s), because every request still recomputed its prefix.
- Dynamo scores cost = (prefill blocks - cached blocks) + decode load, accepting some recomputation to avoid hot GPUs; cache credit is a tunable trade-off between TTFT and inter-token latency.
- Any early change in the prompt (e.g. a timestamp in the system prompt) changes every later block hash, so keep stable content first and variable content last.
- LLM serving needs continuous batching, prefill/decode disaggregation, PagedAttention and expert parallelism for MoE, unlike simple round-robin over replicated ML models. For RLVR, layer verifiers so correctness (matching result rows) outranks speed.

## Links

- [KV vs. prefix vs. prompt vs. semantic caching](https://www.dailydoseofds.com/p/kv-vs-prefix-vs-prompt-vs-semantic-caching/) — The detailed article the routing section points to. It separates four things all called caching in an LLM stack (the KV cache, engine prefix caching, provider prompt caching and semantic caching), shows what each stores and what breaks it, and gives production practices with code.
- [KV caching in LLMs, explained visually](https://www.dailydoseofds.com/p/kv-caching-in-llms-explained-visually/) — Walks through attention step by step to show how reusing earlier keys and values avoids recomputation per token, then weighs the memory cost using a Llama3-70B example.
- [A beginner-friendly guide to multi-GPU model training](https://www.dailydoseofds.com/a-beginner-friendly-guide-to-multi-gpu-model-training/) — Linked for model sharding strategies; the free part explains why single-GPU training becomes a bottleneck and introduces data parallelism, and the strategies section is members-only. (not read: paywall)

## Packages and tools

- [Amazon SageMaker AI](https://aws.amazon.com/sagemaker/ai/) — AWS ML platform whose serverless model customization runs RLVR jobs with custom reward functions (sponsored text-to-SQL example). · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Coding agent that can drive SageMaker AI agent skills. · area: ai-llm
- [Codex](https://www.npmjs.com/package/@openai/codex) — OpenAI's coding agent, also listed for SageMaker AI skills. · area: ai-llm
- [Kiro](https://kiro.dev) — AWS's agentic IDE, also listed for SageMaker AI skills. · area: ai-llm
- [llm-d](https://github.com/llm-d/llm-d) — Kubernetes-native distributed inference stack whose precise prefix-aware scheduler tracks KV blocks per pod from vLLM events. · area: devops-infra
- [vLLM](https://github.com/vllm-project/vllm) — Serving engine that stores KV in 16-token blocks with chained hashes and publishes block events. · area: ai-llm
- [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) — Distributed inference framework whose KV router scores workers by uncached prefill plus decode load. · area: ai-llm
- [ZeroMQ](https://zeromq.org) — Messaging library vLLM pods use to publish KV cache events to the llm-d index. · area: messaging-queues
- [Kubernetes](https://kubernetes.io) — Container orchestrator; a plain round-robin Service was the later baseline. · area: devops-infra
- [LMCache](https://github.com/LMCache/LMCache) — KV cache layer named among specialized LLM inference engines. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework named among specialized inference engines. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's inference library named among specialized inference engines. · area: ai-llm

## Worth learning next

- Running vLLM on Kubernetes with llm-d or a gateway that does KV-cache-aware routing instead of round-robin Services.
- Designing prompts in Node.js LLM apps for cache hits (stable system prompt and tools first).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/prefix-aware-llm-routing-clearly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18966d21227a07)
