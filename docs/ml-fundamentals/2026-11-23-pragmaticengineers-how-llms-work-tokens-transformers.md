---
title: "How LLMs Work: From Tokens to Transformers"
source: "Pragmatic Engineers"
date: 2026-11-23
topic: ml-fundamentals
tags: [llm, transformers, tokenization, embeddings, scaling-laws]
link: "https://pragmaticengineers.substack.com/p/how-llms-work-from-tokens-to-transformers"
gmail_thread: "1a207d3499ad0ac0"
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

## Links

- [How LLMs Work: From Tokens to Transformers](https://pragmaticengineers.substack.com/p/how-llms-work-from-tokens-to-transformers) — The post has no outbound content links; it builds up an LLM from tokenisation (BPE) and embeddings through self-attention and transformer blocks to self-supervised pre-training, citing the 2017 "Attention Is All You Need" paper, Kaplan's 2020 scaling laws and the 2022 Chinchilla result by name only.

## Packages and tools

- [GPT-2](https://github.com/openai/gpt-2) — OpenAI's 2019 model whose small version (768-dim embeddings, 12 heads, 12 blocks) the post uses for concrete numbers. · area: ai-llm
- [BERT](https://github.com/google-research/bert) — Google's encoder-only model, used to contrast bidirectional encoders with decoder-only generators. · area: ai-llm
- [ChatGPT](https://chatgpt.com/) — OpenAI's chat assistant, the post's example of a decoder-based chat model. · area: ai-llm

## Worth learning next

- How context windows and token counts drive LLM API cost and latency in a backend.
- KV cache and why decoder-only generation is memory-bound at inference time.

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/how-llms-work-from-tokens-to-transformers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a207d3499ad0ac0)
