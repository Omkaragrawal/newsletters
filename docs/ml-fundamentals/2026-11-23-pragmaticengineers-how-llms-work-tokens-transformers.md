---
title: "How LLMs Work: From Tokens to Transformers"
source: "Pragmatic Engineers"
date: 2026-11-23
topic: ml-fundamentals
tags: [llm, transformers, tokenization, embeddings, scaling-laws]
link: "https://pragmaticengineers.substack.com/p/how-llms-work-from-tokens-to-transformers"
---

## Summary

Part one of a beginner-friendly series on how large language models work. It walks from tokenisation to embeddings, self-attention and the transformer block, then explains self-supervised pre-training and scaling laws. The next part covers fine-tuning, RLHF and prompting.

## Key takeaways

- An LLM is trained to predict the next token; abilities like few-shot learning emerge from scale (parameters, data, compute).
- Subword tokenisation (BPE) balances vocabulary size and sequence length; in English one token is roughly three quarters of a word.
- Token IDs map to embedding vectors (768 dims in GPT-2 small, 12,288 in GPT-3) with positional information added because attention reads all tokens at once.
- Self-attention is softmax(QK^T / sqrt(d_k)) V; multi-head attention lets each head learn a different relationship; blocks stack attention, add-and-norm and a feed-forward layer.
- Encoders (BERT) read both directions for understanding tasks; decoders (GPT) only see earlier tokens and generate.
- Chinchilla scaling: for fixed compute, grow model size and training data together (70B on 1.4T tokens beat 280B on 300B tokens).

## Worth learning next

- How context windows and token counts drive LLM API cost and latency in a backend.
- KV cache and why decoder-only generation is memory-bound at inference time.
