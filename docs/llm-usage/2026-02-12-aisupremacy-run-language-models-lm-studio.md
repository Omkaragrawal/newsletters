---
title: "Run Language Models on Your Computer with LM-Studio"
source: "AI Supremacy"
date: 2026-02-12
topic: llm-usage
tags: [local-llms, quantization, gguf, reasoning-models, open-weight-models]
link: "https://www.ai-supremacy.com/p/run-language-models-on-your-computer-llms-diy"
gmail_thread: "19c51d5b0cff034b"
---

## Summary

A guest guide by researcher Benjamin Marie on running open models locally with LM Studio. It walks from installing the app and loading a first model to the parts that decide whether a model runs well: how parameter count turns into memory, which GGUF builds and quantization levels to trust, how to read the speed stats, and when a slower "thinking" model is worth the wait over a fast instruct model.

## Key takeaways

- "Can I run it?" is a memory question: at 16-bit precision each parameter takes about 2 bytes, so 4B parameters need about 8 GB, plus roughly 20% for KV cache and buffers (Gemma 3 4B needs about 10 GB); leave a few GB of headroom or it gets slow and unstable.
- The model should sit in fast memory (GPU VRAM, or Mac unified memory); CPU RAM works but is much slower, and disk is never fast enough. A 24 GB RTX 4090 fits roughly a 10B-class model at 16-bit.
- GGUF files are usually community conversions and almost always quantized, so a bad result may be the build, not the model; prefer builds from bartowski, unsloth, ggml-org or the original maker.
- The number after "Q" (Q4_K_S, Q5...) is the effective bit width: start at Q4_K_S/Q4_K_M and move up to Q5 if VRAM allows; LM Studio's green check is only an estimate of fit.
- Read the stats: tokens/sec is speed, time-to-first-token is prompt processing, "EOS token found" is a normal stop, while a cut-off means max context or output was hit.
- Thinking models help on multi-step, constraint-heavy, ambiguous, debugging and planning prompts but can burn 50,000 internal tokens (about 8 minutes at 100 tok/s); use instruct models for chat, rewriting and short summaries, and cut latency with shorter outputs, cleaner constraints and smaller context.
- Small local models can be confidently wrong (the guide's flag test failed twice), so spot-check with 3 to 5 prompts or a second model before trusting one; and don't treat a thinking trace as an explanation.

## Links

- [Benjamin Marie on X](https://x.com/bnjmn_marie) — The guest author's profile. (not read: failed)
- [The Kaitchup – AI on a Budget](https://kaitchup.substack.com) — Benjamin Marie's newsletter of hands-on tutorials on adapting and running language models on limited hardware. (not read: fetch limit)
- [The Kaitchup notebooks](https://kaitchup.substack.com/p/notebooks) — Index of the 160+ companion notebooks that come with a paid Kaitchup subscription. (not read: fetch limit)
- [The Kaitchup tutorials](https://kaitchup.substack.com/t/tutorials) — Tag page listing the newsletter's hands-on tutorials. (not read: fetch limit)
- [The Salt - Curated AI](https://thesalt.substack.com) — The author's second newsletter, reviewing recent AI research papers for readers who want the science without reading every paper. (not read: fetch limit)
- [Qwen3-VL: DeepStack Fusion, Interleaved-MRoPE, and a native 256K context](https://thesalt.substack.com/p/qwen3-vl-deepstack-fusion-interleaved) — Review of the architecture choices behind the Qwen3-VL vision-language models, including how visual features are fused and the long interleaved context window. (not read: failed)
- [Did the Model See the Benchmark During Training? Detecting LLM Contamination](https://kaitchup.substack.com/p/did-the-model-see-the-benchmark-during) — Explains CoDeC, an NVIDIA method that checks whether adding same-benchmark examples to the prompt changes a model's confidence on each sample, and turns the share of samples where confidence drops into a 0-100% contamination score; the part testing Qwen3, Gemma 3 and Qwen2.5 is for paid subscribers.
- [Making LLMs Think Longer: Context, State, and Post-Training Tricks](https://thesalt.substack.com/p/making-llms-think-longer-context) — Weekly Salt #100 reviewing four papers: QwenLong-L1.5 (long-context reasoning with a memory agent), "State over Tokens" (reasoning tokens as computation state, not explanation), Nemotron-Cascade (domain-by-domain RL) and VersatileFFN (reusing feed-forward layers for capacity without more weights).
- [LM Studio](https://lmstudio.ai/) — The desktop app used in the guide; its site now leads with an agent for building documents, slides and software on local or open models, with desktop and iOS downloads.
- [DeepSeek-V3.2 model card](https://huggingface.co/deepseek-ai/DeepSeek-V3.2) — MIT-licensed 685B-parameter model with DeepSeek Sparse Attention for cheaper long context and RL post-training that mixes reasoning with tool use; the guide uses it to show where a model card states the parameter count.
- [bartowski on Hugging Face](https://huggingface.co/bartowski) — A widely used publisher of GGUF quantizations that the guide recommends trusting. (not read: fetch limit)
- [unsloth on Hugging Face](https://huggingface.co/unsloth) — Publisher of GGUF builds (including the Gemma 3 4B build used in the guide). (not read: fetch limit)
- [ggml-org on Hugging Face](https://huggingface.co/ggml-org) — The organisation behind GGUF and llama.cpp, which also publishes reference GGUF builds. (not read: fetch limit)
- [Choosing a GGUF Model: K-Quants, I-Quants, and Legacy Formats](https://kaitchup.substack.com/p/choosing-a-gguf-model-k-quants-i) — Recommends Q4_K_M as the safest 4-bit default, explains that K-quants and I-quants beat the legacy Q4_0/Q4_1 formats on quality per bit, Q8_0 when memory is not tight, and IQ4_XS for tight budgets though it depends more on how the quant was made; the accuracy/size/speed measurements are paywalled.
- [Qwen3-4B-Thinking-2507](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507) — Small reasoning model from the Qwen team that the guide uses to demonstrate thinking traces and their latency cost. (not read: fetch limit)
- [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) — The non-thinking sibling, faster but less accurate on hard prompts. (not read: fetch limit)

## Packages and tools

- [LM Studio](https://lmstudio.ai/) — Desktop app to download, load and chat with local GGUF models on Windows, macOS and Linux, with a fit estimate per quant. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — CLI/server for running local models, mentioned as the main alternative. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — The inference engine and GGUF format behind most local desktop runners. · area: ai-llm

## Worth learning next

- KV cache sizing: how context length and batch size add memory on top of weights, and how that drives self-hosted inference costs.
- Serving a local model behind an OpenAI-compatible endpoint (LM Studio or Ollama server mode) and calling it from a Node.js service for private, offline workloads.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/run-language-models-on-your-computer-llms-diy
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c51d5b0cff034b)
