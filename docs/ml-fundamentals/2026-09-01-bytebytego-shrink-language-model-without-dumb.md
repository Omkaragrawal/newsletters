---
title: "How to Shrink a Language Model Without Making it Too Dumb"
source: "ByteByteGo"
date: 2026-09-01
topic: ml-fundamentals
tags: [quantization, distillation, local-llms, llm-fundamentals, gpu]
link: "https://blog.bytebytego.com/p/how-to-shrink-a-language-model-without-295"
gmail_thread: "1a05d9cbeb3d1619"
---

## Summary

An explainer on why big models don't fit consumer GPUs (a 70B model at 16 bits is about 140 GB against 24 to 48 GB of VRAM) and the three ways to shrink one: quantization, pruning and knowledge distillation. It walks through block-wise quantization with a worked 4-bit example, explains unstructured versus structured pruning, and shows why distillation works by training a student on the teacher's full probability distribution. It ends with how each technique affects model quality.

## Key takeaways

- Model size is roughly parameters times bytes per weight: 70B weights in BF16 (2 bytes) is 140 GB; at 4 bits it is about 35 GB plus per-block scale factors.
- Block quantization: take a small group of neighbouring weights, set step = max absolute value / (levels per side), store each weight as round(w / step) and keep one scale per block; dequantize as integer times scale.
- BF16 keeps FP32's 8 exponent bits and cuts the mantissa to 7, so it has FP32's range with less detail; FP16 has only 5 exponent bits, which is why BF16 largely replaced it.
- Pruning by magnitude alone is naive; scoring each weight by its size times the typical size of its input (measured on a few hundred sample texts) works better.
- Zeroing weights (unstructured pruning) does little damage but gives no speed-up unless the hardware exploits sparsity; removing whole neurons, heads or layers (structured) shrinks matrices but hurts quality more.
- Distillation trains a smaller student on the teacher's full next-token distribution (soft labels), which carries far more signal than the single correct token.
- Quality impact: 8-bit quantization is nearly lossless, 4-bit and below can hurt; heavy pruning hurts multi-step reasoning; distilled students copy style but may fail on novel problems. The techniques can be stacked.

## Links

- [How to Shrink a Language Model Without Making it Too Dumb](https://blog.bytebytego.com/p/how-to-shrink-a-language-model-without-295) — The article on the web.
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) — Fine-tuning on top of a 4-bit quantized base model with low-rank adapters (not read: from issue text).
- [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323) — One-shot post-training quantization of large transformers to 3 to 4 bits (not read: from issue text).
- [A Simple and Effective Pruning Approach for Large Language Models](https://arxiv.org/abs/2306.11695) — The Wanda method, which prunes by weight magnitude times input activation (not read: from issue text).
- [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531) — The original knowledge-distillation paper on training students with soft targets (not read: from issue text).

## Worth learning next

- GGUF quantization levels (Q4_K_M, Q8_0) in llama.cpp and how they map to the block-scale idea.
- Picking a quantized model for a given VRAM budget, including KV cache memory for long contexts.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-shrink-a-language-model-without-295
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05d9cbeb3d1619)
