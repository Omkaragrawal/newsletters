---
title: "How to Customize a Model to Learn New Tricks"
source: "ByteByteGo"
date: 2026-09-23
topic: ai-engineering
tags: [fine-tuning, lora, qlora, rag, llm-evals]
link: "https://blog.bytebytego.com/p/how-to-customize-a-model-to-learn"
gmail_thread: "1a0cee8f41c74cb0"
---

## Summary

An explainer on when and how to customize a language model: start with prompting and few-shot examples, add RAG for missing or changing information, and fine-tune only when recurring behaviour gaps remain. It covers supervised fine-tuning and RLHF, why full fine-tuning is memory-hungry, how LoRA adapters and QLoRA's 4-bit frozen base cut that cost, how to run a training process (baseline, data splits, rank, learning rate, epochs, overfitting) and how to deploy adapters. The sponsor slot is left out.

## Key takeaways

- Prompting and RAG change what a request supplies, not the model's weights; fine-tune when the same weakness (confused categories, wrong summary focus, style) persists and stuffing more examples into every request gets costly. Keep RAG for facts that change or must be traceable.
- LoRA freezes the base model and trains two small matrices per targeted calculation whose product is added to the original output; adapters start at zero so training begins from the base behaviour. Rank (try 8, 16, 32, 64) sets capacity; higher is not automatically better.
- QLoRA stores the frozen base in 4-bit and trains higher-precision adapters against the quantized model, so a larger model fits the same memory; weights are dequantized for computation but the lost detail is not recovered.
- Set a prompt-only baseline first, then build correct, varied examples; contradictory labels or unsupported claims in targets get learned too.
- Keep separate train, validation and test sets with no near-duplicates leaking across; start with 1-3 epochs and pick the checkpoint before validation performance starts dropping (overfitting).
- Gradient accumulation and gradient checkpointing trade compute for memory alongside LoRA/QLoRA.
- Evaluate the real task and the capabilities you still rely on, since an adapter can improve one behaviour and weaken another; adapters can be swapped per task on one base model or merged into a standalone model.

## Links

- [How to Customize a Model to Learn New Tricks](https://blog.bytebytego.com/p/how-to-customize-a-model-to-learn) — The article itself (not read: from issue text).
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) — The paper introducing low-rank adapters (not read: from issue text).
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) — The paper combining 4-bit quantization with LoRA (not read: from issue text).

## Packages and tools

- [PEFT](https://github.com/huggingface/peft) — Hugging Face library implementing LoRA and QLoRA-style adapters · area: ai-llm

## Worth learning next

- Fine-tune a small model with LoRA on a labelled classification task and compare against a few-shot prompt baseline on a held-out test set.
- Decide per feature whether a gap is a knowledge problem (RAG) or a behaviour problem (fine-tuning).

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-customize-a-model-to-learn
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0cee8f41c74cb0)
