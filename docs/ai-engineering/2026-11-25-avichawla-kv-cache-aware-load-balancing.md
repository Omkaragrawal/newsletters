---
title: "KV cache-aware load balancing, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-25
topic: ai-engineering
tags: [llm-inference, load-balancing, kv-cache, prefix-caching, llmops]
link: "https://blog.dailydoseofds.com/p/kv-cache-aware-load-balancing-clearly"
gmail_thread: "1a210374141a923e"
---

## Summary

The least busy replica is not always the fastest place to send an LLM request, because another replica may already hold the KV cache for most of the prompt. A KV-aware router scores each replica on both the reusable cached prefix and its current load, so it can skip prefill work without piling requests onto one hot worker. The issue opens with a sponsored section on decode being memory-bandwidth bound (SambaNova's dataflow chip).

## Key takeaways

- Agents resend the same instructions, tool definitions and history; prefix caching reuses their attention keys and values, but only on the worker that holds them.
- Block hashes include the preceding context, so changing an early token breaks reuse of everything after it; put stable instructions and tool definitions first in the prompt.
- Always routing to the biggest cache match overloads a popular replica; the router must weigh prefill saved against queueing added (e.g. 1 block left + load 6 beats 4 blocks + load 4).
- Routers keep their cache view current via worker events on cache adds and evictions, or approximate it (the original SGLang router); NVIDIA Dynamo documents a combined cost model.
- SGLang's shared-prefix benchmark reported cache hits rising from 20% to 75% and ~1.9x throughput, but gains depend on traffic having shared prefixes.
- Evaluate routing policies on the same traffic and hardware, measuring TTFT including tail requests, throughput and prefill avoided; more cache hits don't help if waits grow.

## Links

- [KV cache-aware load balancing, clearly explained](https://blog.dailydoseofds.com/p/kv-cache-aware-load-balancing-clearly) — The issue itself; its outbound links go only to the partner (SambaNova) and to the newsletter's own LLMOps course, so there are no separate references. It explains how a router scores replicas on reusable cached prefix and current load, with SGLang and NVIDIA Dynamo as reference designs.

## Packages and tools

- [SGLang](https://github.com/sgl-project/sglang) — Open-source LLM serving framework with its own scheduler and cache-aware router · area: ai-llm
- [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) — NVIDIA's distributed inference framework, cited for documenting a router cost model that combines cache overlap with projected load · area: ai-llm
- [SambaNova](https://sambanova.ai) — AI chip and inference company; its RDU dataflow chip is the subject of the sponsored opener · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Attention kernel that computes attention in on-chip tiles instead of writing the full score matrix to HBM · area: ai-llm

## Worth learning next

- Prefix-caching-friendly prompt layout for agent calls made from a Node.js backend.
- vLLM automatic prefix caching and the NVIDIA Dynamo / SGLang router designs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/kv-cache-aware-load-balancing-clearly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a210374141a923e)
