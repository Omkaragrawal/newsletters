---
title: "How Long Context Inference Is Rewriting the Future of Transformers"
source: "Artificial Intelligence Made Simple"
date: 2026-03-09
topic: ai-engineering
tags: [long-context, kv-cache, llm-inference, inference-cost, attention, quantization]
link: "https://www.artificialintelligencemadesimple.com/p/how-long-context-inference-is-rewriting"
gmail_thread: "19ccf8be9997638b"
---

## Summary

A long deep dive on why long-context serving is so expensive and the four families of fixes. Long context hurts twice: prefill pays quadratic attention compute, and decode is memory-bandwidth bound because every new token has to stream the whole KV cache out of HBM, which shrinks how many users fit on a GPU. The post walks through keeping attention but shrinking the cache (DeepSeek MLA, SnapKV eviction, KIVI quantization, vLLM paging), replacing attention with fixed-size state (Mamba/SSMs, linear attention), hybrids such as Jamba and RecurrentGemma, and distributed exact attention (Ring Attention, context parallelism) plus StreamingLLM. It ends with a pricing stress test of 1B, 3B and 70B models on an 80 GB H100 from 4K to 1M tokens.

## Key takeaways

- Decode cost is about bytes moved, not FLOPs: KV cache size is `2 x L_attn x kv_heads x d_head x n x bytes_per_elem`, and a 70B model on one H100 drops from about 59 concurrent users at 4K context to about 1 at 128K (raw cost roughly $0.34 to $19.84 per million output tokens).
- FlashAttention-style kernels cut memory writes but leave the operation count and cache growth unchanged; they buy runway, not an escape.
- The H100 needs roughly 591 FLOPs per byte to be compute bound (1,979 TFLOPS / 3.35 TB/s); single-token decode is far below that, so trading a little extra compute for fewer bytes almost always wins.
- KV levers stack: low-rank latent caching (MLA, about 93% smaller cache, but needs decoupled RoPE), token eviction (SnapKV, risky because future questions are unknown), asymmetric quantization (KIVI: keys per channel, values per token, about 2.6x less peak memory) and paged allocation (vLLM, removes fragmentation and shares prefixes).
- SSMs and linear attention give O(1) decode memory but blur exact recall; quantization error also compounds through recurrent state, unlike a transformer where a rounding error stays on one token. Linear attention only beats a GQA cache past about 32K tokens.
- Hybrids are today's sweet spot: Jamba keeps 1 attention layer per 8, cutting the cache about 87% and pushing the memory wall back about 8x, at the cost of kernel switching overhead and serving stacks (PagedAttention) that assume the KV cache is the only per-request state.
- Ring Attention keeps exact attention by sharding the sequence across GPUs and scales prefill well (Meta: 1M-token prefill on Llama 3 405B in 77 s on 128 H100s), but decode becomes network bound; StreamingLLM keeps a few "attention sink" tokens plus a rolling window, which is bounded memory but drops the middle of the context.

## Links

- [The Real Cost of Running AI](https://www.artificialintelligencemadesimple.com/p/the-real-cost-of-running-ai) — The author's primer deriving inference cost from first principles: per-layer compute, memory-bound decode and how the KV cache caps users per GPU; it puts the raw compute floor far below API prices and argues on-device inference wins at high usage.
- [NVIDIA H100 specs (Colfax)](https://www.colfax-intl.com/nvidia/nvidia-h100) — Vendor spec page used for the 3.35 TB/s bandwidth and FP16 TFLOPS figures behind the roofline math. (not read: fetch limit)
- [How AI will change in 2026](https://www.artificialintelligencemadesimple.com/p/how-ai-will-change-in-2026) — The author's yearly predictions post, linked as background for where inference efficiency is heading. (not read: fetch limit)
- [DeepSeek-V2 paper (Multi-head Latent Attention)](https://arxiv.org/abs/2405.04434) — Introduces MLA and a MoE design; reports 93.3% smaller KV cache, 42.5% lower training cost and 5.76x generation throughput versus DeepSeek 67B. (not read: fetch limit)
- [DeepSeek MLA explained (oilbeater)](https://oilbeater.com/en/2025/04/14/deepseek-mla/) — Walk-through of how MLA caches small latent vectors instead of full keys and values, and how the up-projection matrices can be folded into fixed weights so MLA saves compute as well as memory.
- [SnapKV](https://arxiv.org/abs/2404.14469) — KV eviction method that watches an observation window at the end of the prompt to pick which earlier tokens each head will need, and drops the rest. (not read: fetch limit)
- [KIVI: tuning-free asymmetric 2-bit KV cache quantization](https://arxiv.org/abs/2402.02750) — Quantizes keys per channel and values per token; about 2.6x less peak memory, up to 4x larger batches and 2.35 to 3.47x throughput on Llama, Falcon and Mistral. (not read: fetch limit)
- [How linearity makes LLMs more energy efficient](https://codinginterviewsmadesimple.substack.com/p/how-linearity-makes-llms-more-energy) — Companion explainer on why linear operations matter for cheap AI compute. (not read: fetch limit)
- [Beyond MatMul: MatMul-free LLMs](https://www.artificialintelligencemadesimple.com/p/beyond-matmul-the-new-frontier-of) — Earlier breakdown of language models that avoid matrix multiplication, cited as an example of linear-algebra tricks. (not read: fetch limit)
- [Bilinear forms explained (Reddit r/learnmath)](https://www.reddit.com/r/learnmath/comments/o0g06h/can_you_please_describe_a_bilinear_form_in/) — Background thread on what a bilinear form is, linked from the linear attention section. (not read: failed)
- [AI x computing chips](https://www.artificialintelligencemadesimple.com/p/ai-x-computing-chips-how-to-use-artificial) — Earlier post on Markovian processes and chip design, linked as an aside in the SSM section. (not read: fetch limit)
- [Jamba: a hybrid Transformer-Mamba language model](https://arxiv.org/abs/2403.19887) — AI21's paper interleaving attention, Mamba and MoE layers (1 attention layer per 7 Mamba) to cut the KV cache while keeping recall. (not read: fetch limit)
- [Ring Attention with Blockwise Transformers for Near-Infinite Context](https://arxiv.org/abs/2310.01889) — Shards the sequence over a ring of devices and overlaps passing KV blocks with blockwise attention compute. (not read: fetch limit)
- [Online normalizer calculation for softmax](https://arxiv.org/abs/1805.02867) — The online softmax trick that lets attention be computed block by block, which Ring Attention and FlashAttention rely on. (not read: fetch limit)
- [Striped Attention: Faster Ring Attention for Causal Transformers](https://arxiv.org/abs/2311.09431) — Assigns tokens round-robin across devices to balance the triangular causal workload; up to 1.45x throughput over plain Ring Attention. (not read: fetch limit)
- [Context Parallelism for Scalable Million-Token Inference](https://arxiv.org/abs/2411.01783) — Meta's paper: 1M-token prefill on Llama 3 405B in 77 s across 16 nodes with 93% parallel efficiency. (not read: fetch limit)
- [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453) — StreamingLLM: keep the first few sink tokens plus a rolling window for stable generation over millions of tokens, with a 22.2x speedup over sliding-window recomputation. (not read: fetch limit)
- [How one startup is breaking NVIDIA's moat](https://www.artificialintelligencemadesimple.com/p/how-one-startup-is-breaking-nvidias) — Earlier post linked on why single-user benchmarks hide concurrency limits. (not read: fetch limit)
- [The real cost of open-source LLMs](https://www.artificialintelligencemadesimple.com/p/the-real-cost-of-open-source-llms) — Earlier post comparing the true cost of self-hosting with API providers. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose PagedAttention stores the KV cache in fixed-size pages to remove fragmentation and share prefixes. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — I/O-aware fused attention kernels (FA-3 on Hopper); faster, but cache size still grows with context. · area: ai-llm
- [Mamba](https://github.com/state-spaces/mamba) — Selective state space model with linear-time sequence modelling and fixed-size decode state. · area: ai-llm
- [flash-linear-attention](https://github.com/fla-org/flash-linear-attention) — Triton kernels for linear attention variants such as GLA and DeltaNet. · area: ai-llm

## Worth learning next

- Do the KV cache sizing for a model you would self-host (GQA heads, context, INT8 vs FP16) and turn it into users per GPU and cost per million tokens.
- Read how vLLM's prefix caching and paged KV work, since the same ideas shape API prompt-caching prices.
- Compare a hybrid model (Jamba, RecurrentGemma) with a pure transformer on a long-document retrieval test before choosing one for RAG.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-long-context-inference-is-rewriting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ccf8be9997638b)
