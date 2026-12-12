---
title: "How LLM Inference Works"
source: "System Design One"
date: 2026-11-03
topic: ai-engineering
tags: [llm-inference, kv-cache, streaming, tokenization]
link: "https://newsletter.systemdesign.one/p/how-llm-inference-works"
gmail_thread: "1a1a13796fe6f946"
---

## Summary

Follows a single chat request ("Why is the sky blue?") through an LLM serving system: tokenization, the context window, prefill, decode, and streaming back to the browser. It explains why prefill is parallel across prompt tokens while decode is sequential and memory-bound, and how the KV cache avoids recomputing keys and values for earlier tokens. The free part ends where the multi-user memory and batching problems begin (the rest is subscriber-only).

## Key takeaways

- Tokenizers (BPE, SentencePiece) turn text into integer token IDs; pricing, context limits and speed are all measured in tokens.
- The context window holds system prompt, history, retrieved docs and tool definitions too; apps must trim, summarize or retrieve when it fills, and long prompts cost more compute and memory.
- Prefill processes all prompt tokens in parallel, builds the KV cache, and dominates Time to First Token along with queueing and network time.
- Decode is autoregressive: one token per step, reusing cached keys/values and repeatedly reading the model weights, which makes memory bandwidth the bottleneck.
- Streaming (usually Server-Sent Events, or WebSockets for two-way cases like voice) improves perceived latency, not generation speed; buffering several tokens per chunk trades smoothness for less overhead.

## Links

- [How LLM Inference Works](https://newsletter.systemdesign.one/p/how-llm-inference-works) — The post itself, which has no outbound content links; the free part follows one chat request through tokenization, the context window, prefill, decode and streaming, and the memory and multi-user serving sections are for paid subscribers.

## Packages and tools

- [SentencePiece](https://github.com/google/sentencepiece) — Google's tokenizer library that runs BPE or Unigram directly on raw text including whitespace, useful for languages without reliable word boundaries. · area: ai-llm
- [ChatGPT](https://chatgpt.com) — OpenAI's chat assistant, used as the example client whose request the post follows. · area: ai-llm

## Worth learning next

- Implement an SSE streaming endpoint in Node.js that proxies an LLM provider's token stream with backpressure handling.
- Continuous batching and PagedAttention (vLLM), covered in the follow-up "How LLM Inference Works at Scale".

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-llm-inference-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a13796fe6f946)
