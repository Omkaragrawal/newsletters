---
title: "What is a Transformer?"
source: "The AI Engineer"
date: 2026-10-22
topic: ml-fundamentals
tags: [transformers, llm-fundamentals, kv-cache, context-window, tokenization]
link: "https://theaiengineer.substack.com/p/what-is-a-transformer"
---

## Summary

A hands-on explainer of the transformer as it matters to someone calling LLM APIs, worked through on GPT-2 small with real numbers. It walks the four parts (tokenizer, embedding table, a stack of identical blocks, final scoring layer), shows block by block how GPT-2 arrives at "Warsaw" for "The capital of Poland is", and explains what attention and the feed-forward network each contribute. It then derives the practical limits: time to first token grows with prompt length, the KV cache eats GPU memory per token, the context window is a hard cap, and models cannot see letters inside tokens.

## Key takeaways

- One pass writes one token: every block runs, the last token's row is compared with every vocabulary row to score the next token, then the chosen token is appended and the loop repeats.
- Attention moves information between tokens (query x key gives match shares, values are added by share); the feed-forward network adds knowledge learned in training. In the GPT-2 example, attention copied "Poland" but the feed-forward layer produced "Warsaw".
- GPT-2 gave "Warsaw" only 10.3% probability; random sampling would pick a wrong token most of the time, which is why the same question can get different answers.
- KV cache cost for Llama 3 70B: 2 x 80 blocks x 8 KV heads x 128 dims x 2 bytes = 327,680 bytes/token, so an 8K-token conversation needs about 2.7 GB on top of ~141 GB of weights.
- Attention work grows with the square of prompt length (doubling the prompt quadruples scores), so long prompts mainly hurt time to first token.
- Cache-shrinking designs: grouped-query attention (Llama 3, 8x smaller), multi-head latent attention (DeepSeek-V3, ~71x), sliding-window layers (Gemma 2), and hybrid Mamba blocks (IBM Granite 4.0-H).
- Long windows are not used evenly: models recall the start and end of long inputs better than the middle, so put key context at the edges and test at real prompt lengths.

## Worth learning next

- Run the 9-line Hugging Face snippet to inspect top-k next-token probabilities for prompts you send in production.
- Prefill vs decode and how KV cache size limits concurrent requests in vLLM.
