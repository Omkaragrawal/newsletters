---
title: "An Animated Guide to Large Language Models"
source: "Machine Learning Pills"
date: 2026-10-07
topic: ml-fundamentals
tags: [llm, transformers, tokenization, next-token-prediction]
link: "https://mlpills.substack.com/p/an-animated-guide-to-large-language"
gmail_thread: "1a1169fd8669ea07"
---

## Summary

The email introduces a 7-minute animated video that builds up from "an LLM only predicts the next token" to a working chatbot. It lists what the video covers with worked numbers: tokens and embeddings, softmax, autoregressive generation, temperature, attention, cross-entropy training loss, instruction tuning and RLHF, limits, and a first GPT-2 run with Hugging Face.

## Key takeaways

- Rule of thumb: 100 tokens is about 75 English words; each token gets an ID, then an embedding vector.
- GPT-2 scores all 50,257 tokens in its vocabulary at each step; softmax exponentiates scores and divides by their sum (e.g. scores 3 and -1 become 20.09 and 0.37) so probabilities sum to 1.
- Temperature reshapes the distribution: in the example, "mat" rises from 57% to 83% at T=0.5 and falls to 45% at T=1.5.
- Training loss is the negative log of the correct token's probability: 0.56 when the right token got 57%, 4.56 when it got 1%.
- A base model continues text (answers a question with another question); instruction tuning and RLHF turn it into an assistant.

## Links

- [An Animated Guide to Large Language Models](https://mlpills.substack.com/p/an-animated-guide-to-large-language) — The post with the embedded video; the email links two related posts ("When should you use LLM?" and one on small language models) without clean URLs.

## Packages and tools

- [transformers](https://github.com/huggingface/transformers) — Hugging Face library; the video runs the next-token loop with its `pipeline` and GPT-2. · area: ai-llm

## Worth learning next

- Sampling parameters (temperature, top-p) and their effect on deterministic API responses.
- Tokenisation costs when budgeting LLM calls in a backend.

## Source

- Issue on the web: https://mlpills.substack.com/p/an-animated-guide-to-large-language
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1169fd8669ea07)
