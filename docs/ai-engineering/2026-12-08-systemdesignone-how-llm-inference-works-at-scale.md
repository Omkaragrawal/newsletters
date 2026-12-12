---
title: "How LLM Inference Works at Scale"
source: "System Design One"
date: 2026-12-08
topic: ai-engineering
tags: [llm-inference, vllm, model-parallelism, mixture-of-experts, gpu]
link: "https://newsletter.systemdesign.one/p/how-llm-inference-works-at-scale"
gmail_thread: "1a2560212aea44ef"
---

## Summary

A primer on inference engines and on how models are spread across GPUs. It compares vLLM, TensorRT-LLM, TGI, SGLang and llama.cpp, then explains tensor, pipeline and expert parallelism and how mixture-of-experts models change memory and routing concerns. The emailed version is a teaser; the autoscaling section is subscriber-only.

## Key takeaways

- vLLM uses PagedAttention (fixed-size KV-cache blocks) to cut wasted GPU memory; SGLang's RadixAttention reuses work for shared prompt prefixes; TGI is in maintenance mode, with vLLM or SGLang recommended instead.
- A 70B model at 2 bytes per parameter needs about 140 GB for weights alone, more than one 80 GB GPU: split the model for capacity, replicate it for throughput.
- Tensor parallelism splits work inside a layer and needs fast links (NVLink); pipeline parallelism assigns layer groups to GPUs and suffers from pipeline bubbles.
- MoE models activate only a few experts per token (Mixtral about 13B active of 47B; DeepSeek-V3 37B of 671B), but all weights must still be stored.
- With expert parallelism, router hot spots queue tokens on one GPU while others idle, so load balancing matters.

## Links

- [How LLM Inference Works at Scale](https://newsletter.systemdesign.one/p/how-llm-inference-works-at-scale) — The post itself, which has no outbound content links; the free part compares inference engines, explains multi-GPU inference and communication overhead, tensor, pipeline and expert parallelism, and mixture-of-experts routing, and the autoscaling section onward is for paid subscribers.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Inference engine that manages the KV cache in fixed-size blocks with PagedAttention; recommended by Hugging Face for new deployments. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's library with kernels tuned for its GPUs and support for splitting a model across several GPUs. · area: ai-llm
- [Text Generation Inference (TGI)](https://github.com/huggingface/text-generation-inference) — Hugging Face's inference server with token streaming and continuous batching, now in maintenance mode. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Inference engine whose RadixAttention reuses cached work for requests sharing a prefix. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Runs quantized models on CPUs and GPUs including Apple Silicon, practical for laptops. · area: ai-llm
- [NVLink](https://www.nvidia.com/en-us/data-center/nvlink/) — NVIDIA's high-bandwidth GPU-to-GPU interconnect that cuts communication overhead in tensor parallelism. · area: devops-infra
- [Mixtral 8x7B](https://mistral.ai/news/mixtral-of-experts) — Sparse MoE model used as the routing example: 8 experts per layer, 2 chosen per token, about 47B total and 13B active parameters. · area: ai-llm
- [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) — MoE model with 671B parameters and about 37B active per token. · area: ai-llm

## Worth learning next

- Prefix caching and how to structure prompts (stable system prompt first) to benefit from it.
- Capacity planning for self-hosted inference: KV-cache memory per request and continuous batching.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-llm-inference-works-at-scale
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2560212aea44ef)
