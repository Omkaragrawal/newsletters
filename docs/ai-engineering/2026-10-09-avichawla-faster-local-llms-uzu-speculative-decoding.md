---
title: "Karpathy’s Trick for Faster Local LLMs Finally Has Proper Tooling"
source: "Daily Dose of Data Science"
date: 2026-10-09
topic: ai-engineering
tags: [llm-inference, speculative-decoding, quantization, local-llms]
link: "https://blog.dailydoseofds.com/p/karpathys-trick-for-faster-local"
gmail_thread: "1a11dac4c651906a"
---

## Summary

A deep dive into why on-device LLM decoding at batch size one is memory-bandwidth-bound and how Mirai's open-source Uzu engine beats that limit on Apple M5 chips by co-designing quantization, Metal kernels and tree-based speculative decoding (DFlash drafter + Weaver adapter + rollback-free verification). It includes measured runs against llama.cpp and MLX, the CLI and OpenAI-compatible local server, and a stdlib Python benchmark client.

## Key takeaways

- At batch size one each token needs a full pass that streams all weights from memory, so throughput caps at bandwidth / model size: 153 GB/s / 5.2 GB ≈ 29 tok/s for a 4-bit 9B model on a base M5, however fast the GPU is.
- Two levers: fewer bytes per pass (quantization) and more accepted tokens per pass (speculative decoding, which spends idle compute to verify several drafted tokens at once).
- Uzu quantizes weights to int4/int8 and activations to int8 on the fly to use the M5's int8 matrix path, and applies a block-diagonal random Hadamard transform (32-wide blocks) to spread outliers before quantizing.
- Parallel drafters produce incoherent sequences ("a few of milk"); Weaver picks among each position's candidates autoregressively and keeps a tree of coherent branches; drafts of 16-32 tokens keep the M5's matrix units busy.
- For Qwen3.5's stateful Gated DeltaNet layers (24 of 32), Uzu computes outputs for the whole draft tree without touching live state and commits only the accepted path, so nothing needs rolling back.
- Measured on a base M5: llama.cpp ~22 tok/s, MLX ~25, llama.cpp with 3-token MTP about 1.6x plain, Uzu 92-117 tok/s at 7.5-9.6 tokens per pass; gains depend on workload (code and maths draft well, open chat less).
- Benchmark fairly: one server at a time, fixed prompt, temperature 0, same output limit, discard the warm-up run, disable prefix cache, and measure quality alongside speed.

## Links

- [Uzu](https://github.com/trymirai/uzu) — Mirai's on-device inference engine with local server and Rust, Swift, Python and TypeScript bindings. (not read: from issue text)
- Mirai's quantization write-up, the "Trees from Marginals" paper (Weaver; reports 24.7% over a DFlash baseline and 4.37x over autoregressive decoding on CUDA/SGLang), and the Uzu rollback-free tree verification note — cited in the article via redirects only. (not read: from issue text)

## Packages and tools

- [Uzu](https://github.com/trymirai/uzu) — Local LLM engine for Apple silicon combining custom quantization, Metal kernels and tree speculative decoding; also exposes an OpenAI-compatible server. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Baseline local engine; supports MTP drafting via `--spec-type draft-mtp`. · area: ai-llm
- [MLX LM](https://github.com/ml-explore/mlx-lm) — Apple's MLX-based LLM runner with `mlx_lm.server`, used as a baseline. · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Python package and tool manager used to install mlx-lm. · area: build-tooling

## Worth learning next

- Roofline thinking for inference: when you're memory-bound vs compute-bound.
- Running a local OpenAI-compatible model server as a dev dependency for a Node.js app.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/karpathys-trick-for-faster-local
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11dac4c651906a)
