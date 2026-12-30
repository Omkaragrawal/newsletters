---
title: "How vLLM works, step by step"
source: "Daily Dose of Data Science"
date: 2026-12-30
topic: ai-engineering
tags: [vllm, kv-cache, inference-serving, speculative-decoding, llm-inference]
link: "https://blog.dailydoseofds.com/p/how-vllm-works-step-by-step"
gmail_thread: "1a2c4603c31e18f1"
---

## Summary

Nine concepts that explain how the vLLM inference engine serves many users on one GPU: prefill versus decode, the KV cache, PagedAttention, continuous batching, chunked prefill, prefix caching, preemption, the GPU memory budget, and which metrics to check when tuning. It opens with a short item on Weaver, an adapter on top of the DFlash drafter that makes speculative decoding about 2.6x faster than regular speculative decoding on a MacBook via the open-source Uzu engine.

## Key takeaways

- Put stable instructions first in prompts: prefix caching reuses KV blocks only for a matching initial run of tokens, so a timestamp at the start of a system prompt invalidates every block after it.
- KV cache sizing: at 64 KiB per token a 30,000-token conversation needs about 2 GiB; on an 80 GiB GPU with 52 GiB of weights and 4 GiB of workspace, about 24 GiB remain, or roughly 12 such conversations.
- PagedAttention stores the cache in fixed-size, non-adjacent blocks mapped by a block table, so requests grow block by block instead of reserving contiguous space for their maximum length, and finished requests free blocks for others.
- Continuous batching swaps finished requests out between decode steps instead of waiting for the longest one; chunked prefill splits a long prompt across steps under a token budget (--max-num-batched-tokens: smaller improves inter-token latency, larger finishes prefills sooner).
- When cache runs out vLLM preempts a request, reclaims its blocks and later rebuilds its cache from tokens already generated (V1), so the user sees a pause, not lost text.
- Prefill is compute-bound; decode at small batch sizes is memory-bandwidth-bound (moving weights and cached keys and values).
- Tuning map: slow first token means check queueing and prefill time; irregular output means inter-token latency and batch budget; frequent pauses mean preemptions and cache use; slow repeated prompts mean prefix-cache hit rate. Read these from /metrics, benchmark with vllm bench serve, and change one setting at a time.
- Speculative decoding with Weaver: a 56.7M-parameter single Transformer layer picks among DFlash's parallel guesses left to right and grows a tree the main model verifies in one pass; Qwen3.5 9B on an M5 MacBook Pro went from 22.0 to 92.1 tokens/s (7.5 tokens per pass), and the paper reports 4.08x on a B200.

## Links

- [Uzu](https://github.com/trymirai/uzu) — Mirai's open-source inference engine for Apple Silicon, which ships DFlash plus Weaver speculative decoding. (not read: from issue text)
- Weaver paper — Reports a 4.08x speedup over standard decoding on a B200 across chat, math and code benchmarks. (not read: from issue text; redirect-only link)
- Why local inference is memory-bound — The newsletter's breakdown of the memory limit on local inference and how Uzu gets past it, with reproducible code. (not read: from issue text; redirect-only link)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM inference engine with PagedAttention, continuous batching, chunked prefill and prefix caching · area: ai-llm
- [Uzu](https://github.com/trymirai/uzu) — Apple Silicon inference engine from Mirai with DFlash plus Weaver speculative decoding · area: ai-llm

## Worth learning next

- Serving an open model with vLLM behind a Node.js API, watching its /metrics in Prometheus, and load-testing with vllm bench serve.
- Prompt layout for cache hits with hosted APIs too (stable system prompt and tools first), which also cuts cost with Claude or OpenAI prompt caching.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-vllm-works-step-by-step
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c4603c31e18f1)
