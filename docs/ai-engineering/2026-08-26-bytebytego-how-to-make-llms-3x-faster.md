---
title: "How to Make LLMs 3X Faster"
source: "ByteByteGo"
date: 2026-08-26
topic: ai-engineering
tags: [speculative-decoding, llm-inference, gpu, kv-cache, vllm]
link: "https://blog.bytebytego.com/p/how-to-make-llms-3x-faster"
gmail_thread: "1a03eb53ed71ad92"
---

## Summary

A deep dive into speculative decoding, the technique that gets 2 to 3x faster LLM generation without changing the output distribution. It starts from why generation is slow (one sequential forward pass per token, each bottlenecked on reading the full weights from GPU memory), then explains how a cheap draft proposes several tokens that the large model verifies in one pass, why the acceptance rule keeps output statistically identical, what drives the acceptance rate, the four common draft sources, and why gains shrink under high concurrency.

## Key takeaways

- Token generation is memory-bandwidth bound: a 70B model at 16-bit precision reads about 140 GB of weights per token, so compute utilisation drops to roughly 20 to 40% during generation versus 90 to 95% during prompt processing; more memory bandwidth speeds generation more than more FLOPs.
- A transformer predicts every position in one pass (thanks to causal masking), so verifying K draft tokens costs about the same as generating one; at the first mismatch the target's own prediction is used, so even a fully rejected draft still yields one correct token.
- The acceptance rule (keep if the target gives the token at least the draft's probability, otherwise keep proportionally, and resample rejections from the adjusted distribution) makes the result lossless; draft length K is usually 3 to 5.
- Acceptance rate depends on the workload: code, summarisation, extraction and RAG answers accept well; creative and open chat accept poorly; higher temperature lowers it, and below about 50% acceptance speculation costs more than it saves. DeepSeek-V3 reported 80 to 90% acceptance for its second predicted token, about 1.8x throughput.
- Draft sources: a smaller sibling model with the same tokenizer (costs VRAM taken from the KV cache), extra prediction heads trained into the target (DeepSeek-V3's multi-token prediction), a cheaper version of the same model (QuantSpec: 4-bit weights and KV cache for drafting, above 1.78x), or n-gram search over the prompt and prior output (zero memory, 2 to 4x when output repeats input).
- Gains fall with load: one evaluation measured 1.96x on a 70B model at batch size 1 but 1.21x at batch 128, and it can drop below baseline; vLLM can disable speculation above a batch size or shrink draft length as concurrency rises. Time to first token does not improve.

## Links

- [How to Make LLMs 3X Faster](https://blog.bytebytego.com/p/how-to-make-llms-3x-faster) — The full article, read from the email; it cites public sources at the end of the web version, which were not listed in the email body.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with speculative decoding, a flag to disable it above a batch size, and dynamic draft length. · area: ai-llm
- [QuantSpec](https://arxiv.org/abs/2502.10424) — Self-speculative decoding that drafts with 4-bit weights and a 4-bit KV cache of the same model. · area: ai-llm

## Worth learning next

- Memory-bound vs compute-bound inference: arithmetic intensity, batching and why prefill and decode behave so differently.
- How to measure speculative decoding on your own traffic (acceptance length, tokens per second per request, throughput at your real batch sizes) before turning it on.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-make-llms-3x-faster
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03eb53ed71ad92)
