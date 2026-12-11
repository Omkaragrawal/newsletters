---
title: "Mac Studio vs DGX Spark vs RTX 5090"
source: "The AI Engineer"
date: 2026-10-28
topic: ai-engineering
tags: [local-llms, llm-inference, gpu, memory-bandwidth, quantization]
link: "https://theaiengineer.substack.com/p/mac-studio-vs-dgx-spark-vs-rtx-5090"
---

## Summary

A buying guide for running coding models locally that reduces the decision to memory. Memory size decides whether a model runs at all (if the weights spill to system RAM, even the fastest card crawls), memory bandwidth decides decode speed, compute decides prompt-processing speed, and software (CUDA/vLLM vs MLX) decides portability to company servers. With October 2026 prices it compares an RTX 5090 desktop (32 GB, very fast), a 128 GB Mac Studio (cheapest way to hold ~100 GB models) and a 128 GB DGX Spark (the CUDA option), and ends with a rent-vs-buy break-even.

## Key takeaways

- Size first: at 4 bits, a model needs a little over 0.5 GB per billion parameters (a 27B model is ~17 GB). gpt-oss-120b (63.4 GB) on a 32 GB RTX 5090 ran at 3.4 tok/s with half the weights in system RAM; a 96 GB card with the same bandwidth ran it at 196 tok/s.
- Decode speed is capped near memory bandwidth / bytes read per token: a dense 17 GB model on the Spark's 273 GB/s caps around 16 tok/s (11.6 measured). MoE models read only active experts, and speculative decoding lets one weight read verify several drafted tokens, lifting effective speed above the cap.
- Prefill is compute-bound: after a large tool output, the RTX 5090 paused ~2 s before writing while a laptop-class Mac paused up to 39 s. In the measured coding sessions, prefill was 22-41% of time and decode the rest.
- Session time ~ tokens written / decode speed + new prompt tokens / prefill speed; tools like Ollama, llama.cpp and MLX print both rates.
- Gotchas: macOS gives the GPU only ~75% of unified memory by default (`sudo sysctl iogpu.wired_limit_mb=...` raises it until reboot); vLLM runs only on the NVIDIA boxes, so MLX setups must be redone for production; some Sparks shut down under sustained load.
- Rent before buying: at ~$0.69/h for a rented RTX 5090 or ~$0.75/h for a Spark, the purchase price buys roughly 13-23 months of 24/7 rental; measure your model on rented hardware first.

## Worth learning next

- Capacity maths for self-hosted inference: weights + KV cache per concurrent request, and how MoE changes bandwidth needs.
- vLLM vs Ollama vs llama.cpp for serving an internal coding model to a team.
