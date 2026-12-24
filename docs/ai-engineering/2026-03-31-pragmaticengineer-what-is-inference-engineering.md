---
title: "What is inference engineering? Deepdive"
source: "The Pragmatic Engineer"
date: 2026-03-31
topic: ai-engineering
tags: [inference, quantization, speculative-decoding, kv-cache, autoscaling, open-models]
link: "https://newsletter.pragmaticengineer.com/p/what-is-inference-engineering"
gmail_thread: "19d44ddd89d2e399"
---

## Summary

An excerpt from Baseten engineer Philip Kiely's free book "Inference Engineering", introduced by Gergely Orosz. It argues inference engineering is spreading beyond frontier labs because open models now match closed ones within weeks, and companies can tune them for latency, uptime and cost. It defines the three layers of an inference platform (runtime, infrastructure, tooling), when the investment pays off, the hardware and software stack (NVIDIA GPUs, CUDA, PyTorch, vLLM, SGLang, TensorRT-LLM, Dynamo), autoscaling and multi-cloud capacity, and five speed-ups: quantization, speculative decoding, prefix caching, tensor and expert parallelism, and prefill/decode disaggregation.

## Key takeaways

- Prefix caching only reuses the KV cache up to the first token that differs, so put stable content (system prompt, tools, shared documents) first and novel tokens as late in the prompt as possible.
- Open models on dedicated deployments can beat closed APIs on three axes: latency tuned for real time, four nines of availability versus roughly two for big APIs, and often 80%+ lower cost at scale; until usage and requirements are clear, off-the-shelf APIs are the better choice.
- Quantizing one precision level (16 to 8 bit) typically gives 30-50% speed, not 2x; floating-point formats (FP8 E4M3, MXFP8) keep outliers better than integers, weights are least sensitive, KV cache moderate and attention/softmax most sensitive, so attention usually stays at full precision.
- Speculative decoding helps tokens per second, not time to first token; it works best at low batch sizes with short, high-acceptance draft sequences, degrades with higher temperature, and must be switched off when the batch saturates compute.
- Traffic-based autoscaling has five knobs (min and max replicas, window, scale-down delay, concurrency target); combine it with utilisation signals because a few huge uncached prompts can saturate GPUs at low request counts.
- Tensor parallelism is the default for multi-GPU serving (lower per-user latency, needs fast NVLink); expert parallelism raises total throughput for MoE models with less inter-GPU traffic; disaggregation runs compute-bound prefill and memory-bound decode on separate workers, ideally conditionally.

## Links

- [Inference Engineering (free book)](https://www.baseten.co/inference-engineering/) — Philip Kiely's book on serving generative models in production; this deepdive is about 10% of it. (not read: fetch limit)
- [Inference Engineering, online edition](https://www.baseten.co/inference-engineering/book/) — The book's chapters on runtime, infrastructure and tooling, readable on the web. (not read: fetch limit)
- [Baseten speculative decoding introduction](https://www.baseten.co/blog/a-quick-introduction-to-speculative-decoding/) — Baseten's primer on draft-and-verify decoding, background for approach #2. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source, hardware-agnostic LLM inference engine under the Linux Foundation. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LMSYS's fast serving framework for LLMs and vision-language models. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's optimised inference library for LLMs on its GPUs. · area: ai-llm
- [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) — Orchestration layer above inference engines for large distributed and disaggregated deployments. · area: ai-llm
- [PyTorch](https://pytorch.org/) — Deep learning framework most inference engines build on. · area: ai-llm
- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Library and model hub for transformer models. · area: ai-llm
- [Diffusers](https://github.com/huggingface/diffusers) — Hugging Face library for diffusion models. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fast, memory-efficient attention kernel used in inference runtimes. · area: ai-llm
- [Kubernetes](https://kubernetes.io/) — Container orchestration used to autoscale model replicas within a cluster. · area: devops-infra

## Worth learning next

- Prompt layout for cache hits with hosted APIs (Anthropic and OpenAI prompt caching), since the same prefix rule applies.
- GPU autoscaling on Kubernetes (KEDA or custom metrics) for model-serving pods.
- Running a small open model with vLLM locally to measure TTFT, TPS and the effect of quantization.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/what-is-inference-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d44ddd89d2e399)
