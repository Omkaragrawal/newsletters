---
title: "Chunked Prefill, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-10-07
topic: ai-engineering
tags: [llm-inference, vllm, latency, kv-cache]
link: "https://blog.dailydoseofds.com/p/chunked-prefill-clearly-explained"
gmail_thread: "1a113b98affcd9a7"
---

## Summary

A short explainer on chunked prefill in vLLM: how splitting a long prompt's prefill into chunks stops it from freezing token streaming for requests already decoding, and the latency trade-off that chunk size controls. The issue opens with a note on Datalab's Surya OCR model.

## Key takeaways

- Prefill (whole prompt in parallel, compute-bound, builds the KV cache, emits the first token) and decode (one token at a time, memory-bandwidth-bound) compete for the same GPU iterations.
- Without chunking, a new 32K-token prompt is processed in one pass and every active stream stalls until it finishes.
- Smaller chunks return control to the scheduler more often and smooth inter-token latency for active users; larger chunks finish the new request's prefill in fewer passes and improve its time to first token.
- Chunks that are too small add overhead because each later chunk re-reads more of the KV cache from earlier chunks.
- Mixing prefill chunks with decodes in one batch uses compute and memory bandwidth together; in vLLM V1, `--max-num-batched-tokens` is the main knob.
- Chunking does not reduce the total work of a long prompt, it only spreads it out.

## Links

- [Chunked Prefill, clearly explained](https://blog.dailydoseofds.com/p/chunked-prefill-clearly-explained) — The post itself; the only other link is to the Surya OCR repo (listed under tools).

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose V1 scheduler does chunked prefill, tuned with `--max-num-batched-tokens`. · area: ai-llm
- [Surya OCR](https://github.com/datalab-to/surya) — Datalab's 650M-parameter OCR model (91 languages, layout, tables, handwriting, math), runs on CPU, GPU or MPS. · area: ai-llm

## Worth learning next

- TTFT vs inter-token latency as SLOs for an LLM-backed API.
- Continuous batching and KV cache paging in vLLM.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/chunked-prefill-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a113b98affcd9a7)
