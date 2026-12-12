---
title: "Put the reusable part of your chatbot's prompt first"
source: "newline"
date: 2026-12-01
topic: ai-engineering
tags: [prefix-caching, vllm, kv-cache, prompt-design, inference-latency]
link: "https://www.newline.co/@Dipen/optimizing-llm-performance-with-prefix-caching--ff1eb6fe"
gmail_thread: "1a2314f11a7aa821"
---

## Summary

Explains how prefix caching in LLM serving engines like vLLM reuses the key-value attention states computed during prefill when a new prompt starts with exactly the same tokens as an earlier one. Ordering the prompt so the stable parts (system instructions, tool schemas, examples) come first and the variable parts (retrieved documents, user message) come last maximises reuse, while even a whitespace change early in the prompt breaks it.

## Key takeaways

- Prefill builds KV tensors for every prompt token; decode reads them while generating. If the next request shares the same token prefix, the engine loads cached KV states and only prefills the remainder.
- Put system instructions, tool schemas and few-shot examples first, then retrieved context and the user turn; keep that opening byte-for-byte stable across requests.
- vLLM caches in blocks hashed by their contents and all preceding tokens, so a divergence mid-block loses the whole block and everything after it.
- Reported impact: time to first token for a ~10K-token prompt on Qwen3-32B dropped from 4.3 s cold to 0.6 s cached.
- Verify with `enable_prefix_caching=True`, timing a cold and a warm request capped at one output token; in production track both request hit rate and the fraction of input tokens served from cache, and watch cache pollution from one-off prompts and duplicate blocks under load.

## Links

- [Optimizing LLM Performance with Prefix Caching](https://www.newline.co/@Dipen/optimizing-llm-performance-with-prefix-caching--ff1eb6fe) — The full newline article behind this email; the public preview says reusing cached attention state for shared prompt openings cuts time to first token and cost, and that cache memory grows with context length. It has no outbound links.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose block-based prefix caching (enable_prefix_caching=True) reuses KV states for identical prompt openings · area: ai-llm
- [Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B) — Open-weight model used in the reported cold versus warm cache timing (4.3 s versus 0.6 s to first token on a ~10,000-token prompt) · area: ai-llm

## Worth learning next

- Prompt caching on hosted APIs (Anthropic and OpenAI cache breakpoints and pricing) and how to structure Node.js prompt builders to keep prefixes stable.
- KV cache memory sizing and paged attention in vLLM for self-hosted inference.

## Source

- Issue on the web: https://www.newline.co/@Dipen/optimizing-llm-performance-with-prefix-caching--ff1eb6fe
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2314f11a7aa821)
