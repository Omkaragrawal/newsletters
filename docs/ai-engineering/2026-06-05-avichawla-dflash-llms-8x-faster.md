---
title: "Researchers Found a Way to Make LLMs 8.5x Faster!"
source: "Daily Dose of Data Science"
date: 2026-06-05
topic: ai-engineering
tags: [speculative-decoding, llm-inference, diffusion-models, vllm, performance]
link: "https://blog.dailydoseofds.com/p/researchers-found-a-way-to-make-llms"
gmail_thread: "19e949c2b25cdcf8"
---

## Summary

A short issue on DFlash, a speculative-decoding variant that replaces the usual autoregressive draft model with a small block-diffusion model. Classic speculative decoding already beats one-token-at-a-time decoding by letting a small model guess several tokens that the big model verifies in one pass, but the drafter itself still guesses token by token, which caps gains at roughly 2-3x. DFlash drafts the whole block in one parallel step and conditions the drafter on hidden states taken from several layers of the target model, so its guesses are better and its cost does not grow with draft length. The demo shows 48.5 tokens/s for vanilla decoding against 415 tokens/s with DFlash on the same model.

## Key takeaways

- The new bottleneck in speculative decoding is the drafter: if it is autoregressive, drafting K tokens costs K small forward passes, so real speedups stall at 2-3x; a block-diffusion drafter proposes all K tokens in one pass and its cost stays flat as K grows.
- Feeding the drafter hidden features from multiple layers of the target model (injected into every draft layer) raises acceptance rates compared with a drafter that predicts from scratch.
- Verification semantics are unchanged: keep the accepted prefix, let the target model fix the first wrong token, so output quality matches normal decoding and the worst case is no slower.
- Reported demo: 48.5 tok/s vanilla vs 415 tok/s with DFlash (about 8.5x); the claim of zero quality loss comes from the lossless verification step, not a separate eval in the post.
- It already plugs into vLLM, SGLang and Hugging Face Transformers, with ready draft models for Qwen3, Qwen3.5, Llama 3.1, Kimi-K2.5 and gpt-oss.

## Links

- [Speculative decoding in LLMs](https://www.dailydoseofds.com/p/speculative-decoding-in-llms/) — The newsletter's earlier deep dive: a small draft model proposes K tokens, the large model checks them in one parallel pass, same-tokenizer pairs give 1.5-3x, and single-model variants (EAGLE, Medusa, self-speculative) remove the second model.
- [Diffusion models crash course, part 1](https://www.dailydoseofds.com/diffusion-models-part-1/) — Course on diffusion models from theory and maths through training, inference and engineering. (not read: fetch limit)
- [DFlash on GitHub](https://github.com/z-lab/dflash) — Code and draft models for block-diffusion speculative decoding, with vLLM, SGLang and Transformers integrations. (not read: fetch limit)
- [KV caching in LLMs, explained visually](https://www.dailydoseofds.com/p/kv-caching-in-llms-explained-visually/) — Steps through attention to show why caching earlier keys and values removes per-token recomputation, and sizes the memory cost with a Llama3-70B example.

### Further reading from the newsletter

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Fourteen-part course on building agentic systems. (not read: fetch limit)
- [Building RAG systems crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring. (not read: fetch limit)
- [Quantization: run models on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Techniques for shrinking models to run on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [A crash course on causality, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for answering business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed training. (not read: fetch limit)
- [5 ways to test ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Shadow, A/B, canary and related rollout tests, with code. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-preserving training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Covers distillation, pruning, low-rank factorisation and quantisation, with a PyTorch distillation example.

## Packages and tools

- [DFlash](https://github.com/z-lab/dflash) — Block-diffusion drafter for speculative decoding with ready draft models for popular open LLMs. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine; DFlash integrates with it. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework with DFlash support. · area: ai-llm
- [Transformers](https://github.com/huggingface/transformers) — Hugging Face model library; DFlash drafters load through it. · area: ai-llm

## Worth learning next

- How speculative decoding settings (draft length, acceptance rate) show up in vLLM serving metrics, as a basis for cost per token planning.
- KV cache sizing and paging, since it sets the memory ceiling for any faster decoding scheme.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/researchers-found-a-way-to-make-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e949c2b25cdcf8)
