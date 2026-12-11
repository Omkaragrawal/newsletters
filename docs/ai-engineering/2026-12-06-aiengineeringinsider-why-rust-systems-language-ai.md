---
title: "Why Rust Is Becoming the Systems Language of AI Engineering"
source: "AI Engineering Insider"
date: 2026-12-06
topic: ai-engineering
tags: [rust, llm-inference, interview-prep, performance]
link: "https://aiengineeringinsider.substack.com/p/why-rust-is-becoming-the-systems"
---

## Summary

Argues that while Python remains the control plane for AI (research, training, glue), the data plane that tokenises, batches, schedules and streams is increasingly written in Rust (tokenizers, safetensors, uv, Ruff, Polars, Qdrant). It gives six reasons, is honest about where Rust is the wrong choice, sketches the job market, and lists 50 interview questions spanning Rust, async, Python interop, LLM inference, RAG and production design.

## Key takeaways

- No garbage collector means predictable tail latency (TTFT and inter-token p99); memory safety removes a class of bugs (about 70% of Microsoft's fixed vulnerabilities were memory-safety issues).
- Ownership plus `Send`/`Sync` moves data-race bugs to compile time; Tokio for async network I/O, Rayon for CPU work like tokenisation, bridged so async code never blocks.
- PyO3 + maturin let you move a hot path to Rust behind a normal Python import (a chunk + top-k routine went from 44 ms to 7.5 ms in their lab).
- Scheduling beats micro-optimisation: continuous batching hit about 1,676 vs 655 tokens/s for static batching in their simulation; paged KV cache, prefix caching and admission control are where serving cost is won.
- Don't use Rust for training loops, custom GPU kernels, fast-changing prototypes, or teams with no Rust experience (expect 2-3 months to production productivity).
- Useful interview answers beyond Rust: KV cache size = 2 x layers x KV heads x head dim x bytes x tokens; route by prompt-prefix hash for cache hits; manual Kafka offset commits after durable writes plus idempotent file names; filter vector search per tenant during HNSW search, not after; graceful shutdown that matches Kubernetes `terminationGracePeriodSeconds`.

## Worth learning next

- Native addons for Node.js hot paths (napi-rs) as the JS equivalent of PyO3.
- Continuous batching and paged attention as used by vLLM.
- Kafka consumer patterns for at-least-once with idempotent sinks.
