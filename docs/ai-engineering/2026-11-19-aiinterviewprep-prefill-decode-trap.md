---
title: "AI Agent Engineering Interview #48 - The Prefill-Decode Trap"
source: "AI Interview Prep"
date: 2026-11-19
topic: ai-engineering
tags: [llm-inference, latency, kv-cache, speculative-decoding, prompt-caching]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-48"
gmail_thread: "1a1f32ade8aee4a0"
---

## Summary

An interview-style explainer on why "buy faster GPUs" only fixes half of a slow agent. Prefill (processing the prompt) is compute-bound and sets time-to-first-token, while decode (one token at a time) is memory-bandwidth-bound and sets time-per-output-token, so each needs different fixes.

## Key takeaways

- Prefill pushes the whole prompt through in one pass: large matmuls, so more FLOPs help TTFT.
- Decode re-reads all weights plus the growing KV cache for every token: low arithmetic intensity, so tensor cores sit idle and long generations get slower.
- Fix TTFT by sending fewer tokens (trim tool output, drop stale history) and keeping context append-only so the prefix cache stays valid.
- Fix TPOT by moving fewer bytes: quantise weights and KV cache, prefer GQA/MLA models, use speculative decoding, and generate fewer tokens (constrained decoding, lower reasoning effort).
- At scale, disaggregate prefill and decode onto separately sized GPU pools; measure both against the roofline before buying hardware.

## Links

- [AI Agent Engineering Interview #48 - The Prefill-Decode Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-48) — The post itself, read from the email. It separates LLM inference into compute-bound prefill, which sets time to first token, and memory-bandwidth-bound decode, which sets time per output token, and lists fixes for each: fewer prompt tokens and an append-only prefix cache for prefill, and quantization, GQA or MLA models, speculative decoding and shorter outputs for decode. It has no outbound links.

## Worth learning next

- Prompt/prefix caching rules of your LLM provider and how to structure agent context for cache hits.
- The roofline model and arithmetic intensity.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-48
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f32ade8aee4a0)
