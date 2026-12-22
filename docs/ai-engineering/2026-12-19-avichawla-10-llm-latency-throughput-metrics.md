---
title: "10 LLM Latency and Throughput Metrics"
source: "Daily Dose of Data Science"
date: 2026-12-19
topic: ai-engineering
tags: [llm-inference, inference-latency, llm-serving, metrics, kv-cache, latency]
link: "https://blog.dailydoseofds.com/p/10-llm-latency-and-throughput-metrics"
gmail_thread: "1a28b4484b5649f9"
---

## Summary

Total response time hides where an LLM request actually spends its time. The issue walks through ten serving metrics (queue time, prefill time, TTFT, inter-token latency, TPOT, end-to-end latency, p95, output token throughput, request throughput and goodput), how each is measured and which problem each one helps diagnose. It closes with a recipe for sizing a deployment by plotting throughput against goodput as load increases.

## Key takeaways

- Break TTFT into queue time + prefill + network before optimising: if 120 ms of a 250 ms TTFT is prefill, halving prefill only gets you to 190 ms, so you know the payoff before you build anything.
- A growing queue under steady traffic means the inference server is falling behind; plot queue time next to queue depth.
- Prompt order decides prefix-cache reuse: put the shared document first and the varying question last, or the server reprocesses the document on every request (RAG with differently ordered chunks has the same problem).
- TPOT is an average and hides stalls (gaps of 40, 80, 30 ms average the same as 50, 50, 50); look at inter-token gaps, and at the client remember one streamed chunk can hold several tokens.
- Never add per-stage p95s: compute each request's total time first, then take the percentile.
- Bigger batches raise output tokens/sec while each user waits longer between tokens, so track TPOT alongside throughput; request throughput falls as replies get longer, so compare deployments on the same prompts and output lengths.
- Goodput counts only requests that met every latency target (for example TTFT under 300 ms and E2EL under 500 ms with `vllm bench serve --goodput ttft:300 e2el:500`); where throughput and goodput curves diverge, split misses into slow starts (queue, prefill) and slow finishes (reply length, token gaps).
- In vLLM with chunked prefill, a smaller `max_num_batched_tokens` reduces decode pauses for active users at the cost of a longer wait for new requests.

## Links

- [10 LLM latency and throughput metrics, explained visually](https://blog.dailydoseofds.com/p/10-llm-latency-and-throughput-metrics) — The post itself: each metric with a worked numeric example and a diagram. (not read: from issue text)
- RAG Systems course, Parts 12 to 15 — Paid course parts on why prefix caching often fails in RAG, preloading knowledge into the KV cache, compressing that cache, and Block-Attention/Cartridges for reusable document representations. Links in the email are tracked redirects only. (not read: from issue text)
- LLMOps course, Parts 1 to 14 — The newsletter's course series from LLMOps fundamentals through prompting, context engineering, memory, evaluation, fine-tuning, inference optimisation (KV cache, PagedAttention, speculative decoding) and serving with vLLM. Links in the email are tracked redirects only. (not read: from issue text)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference server; `vllm bench serve` reports TTFT, E2EL percentiles and goodput, and `max_num_batched_tokens` tunes chunked prefill. · area: ai-llm

## Worth learning next

- Instrument an LLM-calling Node.js service with TTFT, inter-token gaps, E2EL and token counts per request (OpenTelemetry histograms) so regressions can be split into queueing, prefill and decode.
- Prefix caching and KV-cache reuse in vLLM, and how prompt layout affects it.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/10-llm-latency-and-throughput-metrics
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28b4484b5649f9)
