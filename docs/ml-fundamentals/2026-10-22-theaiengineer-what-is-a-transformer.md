---
title: "What is a Transformer?"
source: "The AI Engineer"
date: 2026-10-22
topic: ml-fundamentals
tags: [transformers, llm-fundamentals, kv-cache, context-window, tokenization]
link: "https://theaiengineer.substack.com/p/what-is-a-transformer"
gmail_thread: "1a161434ea1841ba"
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

## Links

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The arXiv page for the 2017 paper that introduced the Transformer, a model built only on attention with no recurrence or convolution, which trained faster and set new machine-translation records.
- [config.json, Meta-Llama-3-70B](https://huggingface.co/NousResearch/Meta-Llama-3-70B/blob/main/config.json) — The config.json for Llama 3 70B on Hugging Face, listing its architecture values such as 80 layers, 64 attention heads, 8 KV heads and a hidden size of 8192, which you need to estimate KV cache size.
- [A postmortem of three recent issues](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues) — Anthropic explains three infrastructure bugs from August to early September 2025 that intermittently degraded Claude's answers: a context-window routing error, output corruption from a misconfiguration, and a compiler bug in approximate top-k sampling. It says load was not the cause and describes better evals, continuous production checks and debugging tools.
- [M5 Ultra Mac Studio Review: The Dream Mac for Local AI Agents](https://www.macstories.net/stories/m5-ultra-mac-studio-review-the-dream-mac-for-local-ai-agents/) — MacStories' review of the M5 Ultra Mac Studio with 256 GB of RAM for running AI agents on local models, with prompt-processing and generation speed gains over the M3 Ultra and a comparison with an RTX 5090 PC.
- [Meta-Llama-3-70B model card](https://huggingface.co/meta-llama/Meta-Llama-3-70B) — Meta's model card for Llama 3 70B, which uses grouped-query attention. (summary from the article)
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — DeepSeek's report on its mixture-of-experts model, including multi-head latent attention that shrinks the KV cache. (summary from the article)
- [Gemma 2: Improving Open Language Models at a Practical Size](https://arxiv.org/abs/2408.00118) — Google's Gemma 2 paper, which mixes local sliding-window and global attention layers. (summary from the article)
- [IBM Granite 4.0: hyper-efficient, high performance hybrid models for enterprise](https://www.ibm.com/new/announcements/ibm-granite-4-0-hyper-efficient-high-performance-hybrid-models) — IBM's launch of Granite 4.0, hybrid models that mix Mamba-2 and transformer blocks to cut memory use. (summary from the article)
- [Gemini models](https://ai.google.dev/gemini-api/docs/models) — Google's Gemini API model list with context window sizes. (summary from the article)
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://www.trychroma.com/research/context-rot) — Chroma tested 18 models and found that reliability drops as input length grows, even on simple retrieval tasks. The drop is worse when the question and the answer share fewer words, when distractors are present and on long conversation histories.
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — The paper finds that models answer best when the relevant passage sits at the start or end of a long input and noticeably worse when it is in the middle. The effect shows up even in models built for long contexts.
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) — Georgia Tech Polo Club's interactive browser visualisation of GPT-2 running live. (summary from the article)

## Packages and tools

- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Python library used to load GPT-2 small and inspect its blocks in the walkthrough. · area: ai-llm
- [PyTorch](https://pytorch.org/) — Deep learning framework the example code runs on. · area: ai-llm
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) — Interactive in-browser GPT-2 visualiser recommended for seeing each step. · area: ai-llm
- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU programming platform, mentioned as the layer models run on. · area: ai-llm

## Worth learning next

- Run the 9-line Hugging Face snippet to inspect top-k next-token probabilities for prompts you send in production.
- Prefill vs decode and how KV cache size limits concurrent requests in vLLM.

## Source

- Issue on the web: https://theaiengineer.substack.com/p/what-is-a-transformer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a161434ea1841ba)
