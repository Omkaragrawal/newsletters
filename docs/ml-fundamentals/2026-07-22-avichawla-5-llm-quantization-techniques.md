---
title: "5 LLM Quantization Techniques"
source: "Daily Dose of Data Science"
date: 2026-07-22
topic: ml-fundamentals
tags: [quantization, llm-inference, gpu-memory, inference-optimization]
link: "https://blog.dailydoseofds.com/p/5-llm-quantization-techniques"
gmail_thread: "19f86c08751ac837"
---

## Summary

A visual explainer of five ways to shrink LLM weights to lower precision: round-to-nearest, GPTQ, AWQ, LLM.int8() and quantization-aware training. It starts from why quantization is needed (a 70B FP16 model needs 140 GB for weights, more than any single GPU) and explains that all five methods differ mainly in how and when they deal with the few outlier dimensions that break naive rounding. The sponsor slot covers Checkmarx AI Inventory for tracking AI components as dependencies.

## Key takeaways

- Memory math: 70B params × 2 bytes (FP16) = 140 GB; at 4-bit that drops 4x to 35 GB, which fits one 40 or 48 GB card instead of needing tensor parallelism across H100s (80 GB each).
- Basic scheme: take the tensor's range, split it into 2^b levels (16 at 4-bit), round each weight to the nearest level and keep a scale factor to dequantize at inference.
- Above roughly 6.7B parameters, a handful of hidden dimensions (~0.1% of features) carry values 20x to 100x larger than the rest; they inflate the scale factor and collapse every other value into a few levels, and zeroing them nearly destroys the model.
- RTN uses no calibration data: cheapest, but weakest at low bit widths.
- GPTQ quantizes a few weights at a time and nudges the not-yet-quantized weights to cancel the error, guided by calibration data; a 175B model takes about four GPU hours, but it can overfit to the calibration set.
- AWQ finds the ~1% of weight channels hit by the largest activations and scales them up before rounding (with an inverse scale elsewhere), keeping everything plain INT4; it is less calibration-sensitive, which is why serving engines like vLLM favour it.
- LLM.int8() splits each matmul at load time: outlier dimensions in FP16, the other 99.9% in INT8, results summed; no precomputation (bitsandbytes `load_in_8bit`) but slower, so it suits local dev and QLoRA rather than high-traffic serving.
- QAT rounds weights in the forward pass during a short fine-tune so the model learns to tolerate it; Gemma 3 QAT used about 5,000 steps and its INT4 versions stay close to full precision at about 3x less memory.

## Links

- [Quantization: optimize ML models to run them on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — The newsletter's full deep dive on quantization methods with simplified maths. (not read: fetch limit)

### Further reading from the issue

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on building agentic systems. (not read: fetch limit)
- [RAG crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise sentence scoring. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction sets with statistical guarantees. (not read: fetch limit)
- [Causality crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed ML training. (not read: fetch limit)
- [Testing ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Five ways to test new models safely in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-first ML training. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to compress ML models. (not read: fetch limit)

## Packages and tools

- [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) — Library providing LLM.int8() and 4-bit loading via `load_in_8bit`/`load_in_4bit`, used for QLoRA. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine where AWQ became the standard quantization choice. · area: ai-llm
- [GPTQ](https://github.com/IST-DASLab/gptq) — Reference implementation of the error-compensating post-training quantization method. · area: ai-llm
- [AWQ](https://github.com/mit-han-lab/llm-awq) — Activation-aware weight quantization that protects salient channels by scaling. · area: ai-llm
- [Checkmarx One AI Inventory](https://checkmarx.com/) — Sponsor: catalogues models, SDKs and MCP servers in a codebase down to file and line and exports an AI-BOM. · area: security

## Worth learning next

- Do the memory math for a model you might self-host (weights plus KV cache) and compare FP16, INT8 and INT4.
- Serve an AWQ-quantized model with vLLM and measure latency and quality against the FP16 version.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/5-llm-quantization-techniques
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f86c08751ac837)
