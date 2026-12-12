---
title: "Continuous Batching vs Speculative Decoding"
source: "The AI Engineer"
date: 2026-10-17
topic: ai-engineering
tags: [inference, continuous-batching, speculative-decoding, vllm, gpu]
link: "https://theaiengineer.substack.com/p/continuous-batching-vs-speculative"
gmail_thread: "1a1472fafd545bb9"
---

## Summary

Both techniques spend the same resource: GPU arithmetic that sits idle during decode, because each step is dominated by copying the model's weights from memory. Continuous batching spends it on more users per step (throughput), speculative decoding spends it on more tokens per user (latency). Speculation therefore helps a quiet server and does almost nothing for a busy one. Using the EAGLE-3 authors' own vLLM numbers on Llama 3.1 8B, the speedup was 1.75x at batch 2, 1.36x at 32 and 1.01x at 56.

## Key takeaways

- Decode is memory-bound: for one user, over 99% of a step is copying 16 GB of weights; extra users in the step cost only their own multiplications until the "ridge" (about 295 users on an H100 for this model).
- Continuous batching refills a slot as soon as its reply ends. In Anyscale's test it was about 2x faster than a well-tuned static batch; it is the default in vLLM, SGLang and TensorRT-LLM.
- Long contexts change the picture: every user's KV cache is read every step with almost no compute, so the GPU idles again and speculation can pay even at larger batches.
- Speculation maths: with a 10 ms model step and 1 ms drafter, four guesses with two accepted give three tokens in about 15 ms, roughly halving time per token.
- Low acceptance makes it slower than no drafter: n-gram drafting accepted only 23 to 36% in one benchmark and lost on chat and summaries at every load.
- Measure four things before enabling it: peak concurrency, TPOT target, traffic shape (output spread, predictability, decode share) and context length. Enable chunked prefill and prefix caching first.
- "Lossless" is only true in the maths: one engine matched its own non-speculative output on only 47.7% of prompts, so diff outputs with the flag on and off.

## Links

- [EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test](https://arxiv.org/abs/2503.01840) — The EAGLE-3 paper replaces EAGLE's feature prediction with direct token prediction and fuses features from several layers, so the drafter keeps improving with more training data; it claims speedups up to 6.5x and about 1.4x over EAGLE-2. The article notes the headline was measured one request at a time and its vLLM numbers on Llama 3.1 8B fall from 1.75x at batch 2 to 1.01x at batch 56.
- [How continuous batching enables 23x throughput in LLM inference while reducing p50 latency (Anyscale)](https://www.anyscale.com/blog/continuous-batching-llm-inference) — Anyscale explains continuous batching, which swaps new requests in as earlier ones finish, and benchmarks OPT-13B on one A100: continuous-batching systems beat naive static batching by a wide margin (up to 23x with vLLM) while also lowering median latency. The article takes its roughly 2x gap between tuned static and continuous batching from these results.
- [vLLM documentation](https://docs.vllm.ai/en/latest/) — vLLM's documentation for its open-source inference and serving engine, which started at UC Berkeley's Sky Computing Lab; the article relies on it for continuous batching being always on, with only per-step limits on sequences and tokens to tune.
- [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/abs/2403.02310) — Sarathi-Serve splits prefill into chunks and interleaves them with ongoing decodes so a long prompt does not stall everyone, claiming much higher serving capacity under tail-latency limits (for example 2.6x over vLLM for Mistral-7B on one A100); the article quotes its 28.3x token-gap stretch for an unsliced prompt.
- [A quick introduction to speculative decoding (Baseten)](https://www.baseten.co/blog/a-quick-introduction-to-speculative-decoding/) — Baseten's explainer: a small draft model proposes tokens that the large target model accepts or rejects in one forward pass, giving several tokens per expensive step; it works best for large models at small batch sizes and lowers peak throughput. The article uses its 10 ms model, 1 ms drafter arithmetic.
- [Editing Files at 1000 Tokens per Second (Cursor)](https://cursor.com/blog/instant-apply) — Cursor's May 2024 post on its fine-tuned fast-apply model, which rewrites whole files at about 1,000 tokens per second using speculative edits drafted from the existing file; it reports roughly 13x the speed of plain Llama-3-70B inference and explains why full-file rewrites beat diffs.
- [Speculative Decoding's Hidden Cost: The KV Cache Capacity You Give Up (DigitalOcean)](https://www.digitalocean.com/community/tutorials/speculative-decoding-kv-cache-capacity) — A tutorial on how speculative decoding uses up KV cache capacity and when throughput falls below baseline; the article cites its benchmark where prompt-lookup drafting accepted only 23 to 36 percent of guesses and lost to plain decoding on chat and summaries. Only the page's intro loaded. (not read: failed)
- [MagicDec: Breaking the Latency-Throughput Tradeoff for Long Context Generation with Speculative Decoding](https://arxiv.org/abs/2408.11049) — MagicDec applies speculative decoding to long-context, high-throughput serving with a draft that uses a sparse KV cache, plus a model for choosing the drafting strategy; it claims up to 2.51x speedup for Llama 3.1 8B at batch sizes from 32 to 256 on moderate-to-long sequences without accuracy loss.
- [How we built production-ready speculative decoding with TensorRT-LLM (Baseten)](https://www.baseten.co/blog/how-we-built-production-ready-speculative-decoding-with-tensorrt-llm/) — Baseten describes making speculative decoding production-ready in its TensorRT-LLM Engine Builder (fixing batching, slow first tokens and crashes, adding streaming and structured output); code-generation benchmarks showed latency cuts of up to about 90 percent, but first-token time sometimes worsened and one test got slower.
- [TraceLab: Characterizing Coding Agent Workloads for LLM Serving](https://arxiv.org/abs/2606.30560) — TraceLab releases a trace of about 4,300 real coding-agent sessions (Claude Code and Codex) and finds long autonomous loops, long contexts with short outputs, heavy-tailed tool calls and imperfect prefix-cache hits; the article quotes its 294-to-1 input-to-output ratio with 96 percent of inputs cached.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with continuous batching by default, chunked prefill, prefix caching and speculative decoding (including a per-batch-size draft-length schedule). · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine that also schedules with continuous batching by default. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's LLM inference library; continuous batching by default and the base of Baseten's speculative decoding. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local model runner, named in the comparison of serving engines. · area: ai-llm
- [EAGLE](https://github.com/SafeAILab/EAGLE) — Speculative decoding drafters (EAGLE-1 to EAGLE-3) that add a small trained layer to the target model to guess tokens ahead. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor that uses speculative edits copied from the existing file to apply changes quickly. · area: ai-llm

## Worth learning next

- vLLM scheduler limits, chunked prefill and prefix caching settings
- The roofline model for GPU inference (memory-bound vs compute-bound)
- Measuring TPOT and peak batch size from a vLLM /metrics endpoint

## Source

- Issue on the web: https://theaiengineer.substack.com/p/continuous-batching-vs-speculative
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1472fafd545bb9)
