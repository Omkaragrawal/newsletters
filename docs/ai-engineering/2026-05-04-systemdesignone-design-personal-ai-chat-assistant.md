---
title: "Design a personal AI chat assistant"
source: "System Design One"
date: 2026-05-04
topic: ai-engineering
tags: [genai-system-design, tokenization, kv-cache, model-routing, prompt-caching, rlhf]
link: "https://newsletter.systemdesign.one/p/ai-chat-assistant"
gmail_thread: "19df1f773d684b3a"
---

## Summary

Part 2 of Neo Kim's Generative AI Masterclass, written by Louis-François Bouchard (Towards AI, author of "Building LLMs for Production"). It argues why a company should build its own chat assistant instead of wrapping ChatGPT, Claude or Gemini (privacy and data control, behaviour control, cost at scale, product integration, security), then sets the requirements for a ChatGPT-style assistant on a model API: multi-turn context, streaming, configurable behaviour, prompt-injection resistance, low cost at thousands of conversations a day, and later persistent memory. The free part explains tokenization and how a model becomes a chat assistant (pretraining, SFT, RLHF, scaling laws). The paid rest covers prefill and decode, KV-cache, sampling settings, context engineering, token cost maths, evaluation and an eight-step build.

## Key takeaways

- Build your own assistant when it is the product or a core feature: you control logging and retention (a compliance need in health, legal and finance), the system prompt and guardrails, model swaps and A/B tests, and you can cut cost with prompt caching and model routing.
- Model routing follows from scaling laws: frontier, mini and nano tiers sit at different points on the size/capability curve, so send simple questions to a cheap model and hard ones to an expensive one.
- Tokens are not words: about 10 English words come to 13-15 tokens, code is denser, and non-English text usually costs more tokens per word because BPE vocabularies are built mostly from English. Pricing, context limits and latency all scale with tokens.
- Character-level tasks (counting the r's in "strawberry", reversing words) fail because the model sees subword tokens like "str" + "aw" + "berry", not letters.
- Confident wrong answers trace back to pretraining (likely continuations, not verified facts); system prompts work because post-training (SFT then RLHF) teaches the model to follow developer instructions.
- Start on a provider API; move to self-hosted open models with vLLM, llama.cpp or SGLang only when you outgrow it.

## Links

- [Scaling Laws for Neural Language Models (Kaplan et al., OpenAI)](https://arxiv.org/abs/2001.08361) — Shows language-model loss falls as a predictable power law in parameters, data and compute. (not read: fetch limit)
- [Training Compute-Optimal Large Language Models (Chinchilla, DeepMind)](https://arxiv.org/abs/2203.15556) — Finds that for a fixed compute budget, model size and training tokens should grow together, so many large models were undertrained. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference and serving engine for self-hosted models. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ LLM inference that runs quantised models on CPUs and consumer GPUs. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Fast serving framework for LLMs and vision-language models. · area: ai-llm
- [Auth0](https://auth0.com) — Identity platform (sponsor) with SSO, SCIM and agent-focused features such as token vault and fine-grained authorization for RAG. · area: security

## Worth learning next

- Prefill versus decode and KV-cache sizing, to explain why long chats get slower and pricier on a Node.js streaming backend.
- Designing a model router (classifier or heuristics) plus prompt caching for a high-volume chat service.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/ai-chat-assistant
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df1f773d684b3a)
