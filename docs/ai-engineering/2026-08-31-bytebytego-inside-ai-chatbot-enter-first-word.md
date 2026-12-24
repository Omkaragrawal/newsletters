---
title: "What Happens Inside an AI Chatbot Between Enter and the First Word?"
source: "ByteByteGo"
date: 2026-08-31
topic: ai-engineering
tags: [llm-inference, context-engineering, continuous-batching, kv-cache, prompt-caching, tokenization]
link: "https://blog.bytebytego.com/p/what-happens-inside-an-ai-chatbot"
gmail_thread: "1a0587751ff718a3"
---

## Summary

ByteByteGo walks through the dozen or so stages a chat message passes through before the first word of the reply appears. It covers how the prompt document is assembled (system prompt, tools, memory, retrieved docs, history), why models are stateless, the input safety classifier, tokenization, batching with other users' requests, the prefill and decode phases, KV caching and prompt caching, streaming with output guardrails, and the tool-call loop. The conclusion breaks the familiar two-second pause into its parts.

## Key takeaways

- Prefill (reading the whole input in parallel, compute-bound) is the pause; decode (one token at a time, memory-bandwidth-bound) is the typing. Time to first token grows with conversation length while per-token speed barely changes.
- Models are stateless, so the whole history is resent every turn: with a 1,000-token system prompt and 100-token turns, turn 1 processes about 1,100 tokens and turn 20 about 4,900, which is why input usually dominates spend.
- KV cache for a ~70B model holding an 8k-token conversation can be a few GB per request, so concurrent conversations, not weights, usually cap users per GPU; paged allocation cut wasted cache memory from 60-80% to under 4% and raised throughput 2-4x.
- Cached prompt prefixes are often billed at about a tenth of the input rate and expire after minutes, so put stable content first and changing content last.
- Continuous (step-level) batching gave up to 23x throughput over static batching, but batch composition makes outputs nondeterministic even at temperature 0 (one test saw 80 distinct completions from 1,000 identical prompts).
- Cascaded input safety classifiers (cheap screen, expensive check only on flagged traffic) cut overhead from about 24% to about 1% of compute and harmless refusals from 0.38 to 0.05 percentage points.
- Every tool call restarts the whole pipeline; a 2,000-token instruction block sent across 200 agent calls costs 400,000 input tokens before any real work.
- Tokenizers can need up to 15x more tokens for the same text in some languages, meaning higher cost, slower answers and less usable context.

## Links

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic's guide to curating what goes into a model's limited attention budget, from system prompts and tools to just-in-time retrieval and compaction. (not read: fetch limit)
- [How continuous batching enables 23x throughput in LLM inference](https://www.anyscale.com/blog/continuous-batching-llm-inference) — Anyscale's benchmark of iteration-level batching against static batching, with better throughput and median latency. (not read: fetch limit)
- [Language Model Tokenizers Introduce Unfairness Between Languages](https://arxiv.org/abs/2305.15425) — NeurIPS 2023 paper measuring token counts for the same text across languages, finding up to 15x differences. (not read: fetch limit)

## Worth learning next

- Measuring TTFT and time per output token in your own LLM-backed Node.js endpoints, and streaming responses over SSE.
- Prompt caching layouts for agents: stable system prompt and tools first, volatile context last.
- vLLM PagedAttention and chunked prefill if you self-host models.

## Source

- Issue on the web: https://blog.bytebytego.com/p/what-happens-inside-an-ai-chatbot
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0587751ff718a3)
