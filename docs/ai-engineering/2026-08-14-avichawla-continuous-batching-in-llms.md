---
title: "Continuous Batching in LLMs"
source: "Daily Dose of Data Science"
date: 2026-08-14
topic: ai-engineering
tags: [continuous-batching, vllm, llm-serving, kv-cache, llm-inference]
link: "https://blog.dailydoseofds.com/p/continuous-batching-in-llms"
gmail_thread: "19ffcbae9d549ae5"
---

## Summary

Explains why the fixed batches used in classic ML inference waste GPU time for LLMs, and how continuous batching fixes it. Because decoding produces one token per sequence per forward pass and nobody knows how many tokens a request needs until it emits a stop token, a fixed batch runs at the pace of its longest request. Continuous batching rebuilds the batch at every forward pass (iteration-level scheduling), and selective batching flattens all scheduled tokens into one stream for the token-wise layers while running attention per request. The post walks one step of vLLM's V1 scheduler and the settings that control latency, throughput and preemption. A sponsored segment on an agent CLI is left out.

## Key takeaways

- Decide batch membership at every forward pass: a finished request leaves at the next pass and a waiting one takes its slot, so no GPU slot is held for work that is already done; vLLM, SGLang, TGI and TensorRT-LLM all do this by default.
- vLLM V1 treats prefill and decode the same way: tokens this step = min(target tokens - computed tokens, remaining budget), so a fresh 4,096-token prompt gets 4,096 (or a chunk) and a decoding request gets 1; chunked prefill and prefix caching fall out of the same line.
- `max_num_batched_tokens` is a latency knob as well as a throughput one: around 2,048 keeps inter-token latency tight but under-feeds the GPU; around 16,384 saturates the GPU but every request waits out a longer step. With chunked prefill, pending decodes are filled first and prefills get what's left.
- Selective batching: layer norm, QKV projections and feed-forward blocks run once over the flat (total tokens x hidden) tensor, but attention is split per request because each has its own KV cache length.
- Preemption under KV-cache pressure resets a request to zero computed tokens (V1 dropped swap in favour of recompute), so a 3,900-token prefill is redone. If p99 climbs without a traffic change, check `total_cumulative_preemption_cnt` first, then raise `gpu_memory_utilization`, lower `max_num_seqs` or raise `tensor_parallel_size`.
- Anyscale's OPT-13B benchmark: with varied output lengths, static batching fell to about 81 tokens/s, while vLLM reached 23x the throughput of naive Hugging Face serving on the same A100, with no change to the model.

## Links

- [vLLM V1 scheduler source (vllm/v1/core/sched/scheduler.py)](https://github.com/vllm-project/vllm/blob/main/vllm/v1/core/sched/scheduler.py) — The reference implementation the post walks through: token budget, running requests first, KV block allocation, then waiting requests. (not read: fetch limit)
- [How continuous batching enables 23x throughput in LLM inference (Anyscale)](https://www.anyscale.com/blog/continuous-batching-llm-inference) — The benchmark the post cites comparing static batching, continuous batching and vLLM on OPT-13B. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose V1 scheduler does continuous batching with chunked prefill and prefix caching by default. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine that also batches continuously by default. · area: ai-llm
- [Text Generation Inference](https://github.com/huggingface/text-generation-inference) — Hugging Face's LLM server, listed among engines using continuous batching. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's inference library, also using continuous (in-flight) batching. · area: ai-llm
- [Prometheus](https://github.com/prometheus/prometheus) — Where vLLM exposes the preemption counter to watch. · area: observability

## Worth learning next

- PagedAttention and how KV blocks are allocated, since block pressure drives preemption.
- Load testing an LLM endpoint for p99 inter-token latency at different `max_num_batched_tokens` values.
- Prefill/decode disaggregation as the next step after continuous batching.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/continuous-batching-in-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ffcbae9d549ae5)
