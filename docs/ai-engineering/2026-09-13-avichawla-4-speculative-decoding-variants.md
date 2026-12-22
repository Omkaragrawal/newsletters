---
title: "4 Speculative Decoding Variants"
source: "Daily Dose of Data Science"
date: 2026-09-13
topic: ai-engineering
tags: [llm-inference, decoding, inference-latency, kv-cache, llm-serving]
link: "https://blog.dailydoseofds.com/p/4-speculative-decoding-variants"
gmail_thread: "1a0973891e51c956"
---

## Summary

Speculative decoding speeds up large-model generation by letting a cheap path draft a few tokens, then having the target model verify the whole block in one pass and keep the accepted prefix. The issue walks through the shared draft-then-verify loop and four ways to produce the draft: a separate small model, EAGLE (drafting from the target's hidden states), Medusa (extra prediction heads) and LayerSkip (early exits from the target's own layers), with the serving trade-offs of each.

## Key takeaways

- Judge any variant by accepted tokens per target-model pass after drafting and verification cost; if five drafted tokens are all accepted, one target pass can advance the sequence by six tokens.
- Two-model decoding (small drafter plus unchanged target) is the first thing to try: it needs no retraining and most stacks support it, but it costs a second set of weights and a second KV cache, and works best when tokenizers and model families match.
- EAGLE trains a light module on the target's second-to-top-layer features (reported 2.7x to 3.5x on LLaMA2-Chat 70B) but is tied to one checkpoint; Medusa adds parallel heads and verifies a candidate tree with tree attention, where tree width is the main memory and compute knob.
- LayerSkip needs a checkpoint trained with layer dropout and an early-exit loss, so it is a training-time decision, not something you bolt onto any model.
- Benchmark on the real workload: low-temperature code generation agrees more than creative writing, and heavy batching shrinks the gain; all variants still rely on the KV cache.

## Links

- [4 Speculative Decoding Variants](https://blog.dailydoseofds.com/p/4-speculative-decoding-variants) — The post itself, covering the common loop, the four variants, reported speedups from each paper and how to choose between them. (not read: from issue text)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM inference and serving engine, covered in the series part on serving. · area: ai-llm

## Worth learning next

- KV cache sizing and PagedAttention in vLLM, to see where draft-model memory comes from
- How sampling-based acceptance rules keep the target distribution unchanged
- Measuring tokens/sec and time-to-first-token for a self-hosted model behind a Node.js API

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/4-speculative-decoding-variants
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0973891e51c956)
