---
title: "Speculative Decoding in LLMs"
source: "Daily Dose of Data Science"
date: 2026-05-12
topic: ai-engineering
tags: [speculative-decoding, llm-inference, inference-optimization, vllm, mcp]
link: "https://blog.dailydoseofds.com/p/speculative-decoding-in-llms"
gmail_thread: "19e1e835d97a3266"
---

## Summary

Explains how speculative decoding gets 2-3x more tokens per second from an LLM with mathematically identical output: a small draft model proposes K tokens, the large model verifies all K in one parallel forward pass, and tokens are accepted up to the first rejection, which the large model replaces with its own prediction. It covers implementation (Hugging Face `assistant_model`, vLLM), measured trade-offs on tokenizer matching and draft size, and single-model variants (EAGLE, Medusa, self-speculative LayerSkip/SWIFT). The issue opens with a Hugging Face fine-tuning studio built as an MCP App on the mcp-use SDK, letting you configure LoRA training and chat with the result from Claude.

## Key takeaways

- Why it works: single-token decoding is memory-bandwidth bound, while verifying K draft tokens at once looks like prefill and saturates GPU compute; best case yields K+1 tokens per large-model call, worst case still yields one (same as normal decoding).
- The draft model is 10-100x smaller and costs roughly 1-2% of a target forward pass per token.
- Same-tokenizer draft/target pairs give 1.5-3x speedups; cross-tokenizer pairs (Universal Assisted Generation, Transformers 4.46+) only 1.5-1.9x because of re-encoding overhead.
- Bigger drafters aren't better: Llama 3.2 1B as drafter reached 2.31x, while Llama 3.1 8B hit 2.08x despite a higher acceptance rate, because drafting cost ate the gain.
- Single-model variants remove the second model: EAGLE trains a small head on the target's hidden states, Medusa adds several future-position heads, and self-speculative decoding uses the model's own early layers as drafter with no extra training.
- For most production setups today, a same-family two-model setup is still the simplest route to 2-3x.
- mcp-use lets an MCP tool carry a React UI widget (MCP Apps standard), handling registration, prop mapping, bundling and hot reload.

## Links

- [Hugging Face fine-tuning studio MCP App](https://github.com/patchy631/ai-engineering-hub/tree/main/finetune-studio-mcp-app) — Code for the studio that searches HF Hub models and datasets, formats chat templates, sets LoRA/quantization/batch/learning-rate options and trains via AutoTrain from inside Claude. (not read: failed)
- [mcp-use](https://github.com/mcp-use/mcp-use) — Open-source full-stack framework for building MCP servers and MCP Apps with UI widgets. (not read: fetch limit)
- [LLMOps crash course, part 13: LLM inference](https://www.dailydoseofds.com/llmops-crash-course-part-13/) — Lesson on how inference works: compute-heavy prefill that builds the KV cache versus slower token-by-token decode, metrics such as time to first token, per-token speed, throughput and goodput, and techniques like KV caching and batching. Paid lesson; only the opening is public.
- [72 techniques to optimize LLMs in production](https://www.dailydoseofds.com/p/72-techniques-to-optimize-llms-in-production/) — The publication's catalogue of production LLM optimisation techniques. (not read: fetch limit)

### Further reading from the issue

- [Model Context Protocol crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a 9-part MCP course. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on building agentic systems. (not read: fetch limit)
- [A crash course on building RAG systems, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring. (not read: fetch limit)
- [Quantization: run models on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Quantization techniques for large models on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [A crash course on causality, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed training. (not read: fetch limit)
- [5 ways to test ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Safely testing new models in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-preserving training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to compress ML models. (not read: fetch limit)

## Packages and tools

- [mcp-use](https://github.com/mcp-use/mcp-use) — Framework for MCP servers and MCP Apps with React widgets. · area: ai-llm
- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Exposes speculative decoding via `assistant_model` in `generate()`; UAG for cross-tokenizer drafts since 4.46. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Inference server with speculative decoding support for production. · area: ai-llm
- [AutoTrain](https://github.com/huggingface/autotrain-advanced) — Hugging Face's training service used by the fine-tuning studio. · area: ai-llm
- [EAGLE](https://github.com/SafeAILab/EAGLE) — Speculative decoding with a lightweight head trained on the target's hidden states. · area: ai-llm
- [Medusa](https://github.com/FasterDecoding/Medusa) — Multiple decoding heads predicting future tokens in parallel. · area: ai-llm
- [LayerSkip](https://github.com/facebookresearch/LayerSkip) — Self-speculative decoding using the model's early layers as drafter. · area: ai-llm

## Worth learning next

- Measure tokens/sec in vLLM with and without a same-family draft model on your own prompts; watch acceptance rate versus draft size.
- KV cache and batching interplay with speculative decoding under concurrent load.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/speculative-decoding-in-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1e835d97a3266)
