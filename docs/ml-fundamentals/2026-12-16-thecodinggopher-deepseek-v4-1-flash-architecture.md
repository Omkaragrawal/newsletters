---
title: "A Deep Dive into DeepSeek V4.1 Flash's Architecture"
source: "The Coding Gopher"
date: 2026-12-16
topic: ml-fundamentals
tags: [mixture-of-experts, kv-cache, deepseek, llm-architecture, inference]
link: "https://thecodinggopher.substack.com/p/deepseek-v41-flash-architecture"
gmail_thread: "1a27fcec2d3878e9"
---

## Summary

The free first part of a premium deep dive on DeepSeek's newly released open-weight V4.1-Flash model (MIT licence). It explains three design choices that make a 552B-parameter model cheap to run: a mixture of experts that activates under 2% of weights per token, a split where prompt reading uses only the first half of the layers, and a KV cache of about 890 bytes per token. The detailed rebuild of the numbers, pricing of an agent loop and API-vs-own-GPU checklist are paywalled.

## Key takeaways

- The KV cache is often what fills GPU memory in long contexts; DeepSeek gets about 890 bytes per token (0.93 GB at a million tokens) by caching in only 4 of 40 layers, storing one entry per two tokens in three of them, using 512-value entries and 4-bit numbers.
- Mixture of experts: 384 experts per layer, a router picks 6 plus one shared expert, so a token touches about 9.9B of about 545B expert parameters (1.8%); you pay for the big number in storage and the small number in compute.
- Prefill (reading) and decode (writing) can be treated differently: most prompt tokens go through only the first 20 layers, giving about 8B active parameters while reading and 16B while writing, which matters for agents that send 100K tokens to get 500 back.
- Cheap cache memory is why cached input is so cheap on the API: off-peak, previously seen tokens cost about 50x less than new ones, which rewards stable prompt prefixes.
- The design maps to a general systems question: what to keep, what to recompute and what to look up.

## Links

- [A Deep Dive into DeepSeek V4.1 Flash's Architecture](https://thecodinggopher.substack.com/p/deepseek-v41-flash-architecture) — The post itself; the free part covers mixture of experts, the read-with-half-the-layers split and the 890-byte KV cache, while the full derivation, retrieval of 512 useful tokens among a million and cost checklist are for paid subscribers. (not read: paywall)

## Packages and tools

- [DeepSeek](https://www.deepseek.com/) — Model provider whose open-weight V4.1-Flash and API pricing the post analyses. · area: ai-llm

## Worth learning next

- KV cache sizing: compute bytes per token from a model config (layers, heads, head dim, precision) and what it means for context limits on a GPU.
- Prompt caching in practice: keep a stable prefix in agent requests to hit cached-token pricing.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/deepseek-v41-flash-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27fcec2d3878e9)
