---
title: "Why Rust Is Becoming the Systems Language of AI Engineering"
source: "AI Engineering Insider"
date: 2026-12-06
topic: ai-engineering
tags: [rust, llm-inference, interview-prep, performance]
link: "https://aiengineeringinsider.substack.com/p/why-rust-is-becoming-the-systems"
gmail_thread: "1a247f3bbf4e79e7"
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

## Links

- [rust-for-ai-engineer companion code](https://github.com/aiengineeringinsider/rust-for-ai-engineer) — The public code for the book behind this post: a Cargo workspace of 14 lab crates on ownership, performance, async services, Python interop, ML, LLM inference, RAG, GPU kernels, batching, streaming data and operations.

## Packages and tools

- [tokenizers](https://github.com/huggingface/tokenizers) — Hugging Face's tokenizer library, written in Rust with Python bindings. · area: ai-llm
- [safetensors](https://github.com/huggingface/safetensors) — Default model-weight format with a Rust reference implementation that allows zero-copy, memory-mapped loading; loaders must validate header offsets. · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Rust-built Python package manager, the most admired technology in the 2025 Stack Overflow survey. · area: build-tooling
- [Ruff](https://github.com/astral-sh/ruff) — Rust-built Python linter and formatter. · area: build-tooling
- [pydantic-core](https://github.com/pydantic/pydantic-core) — Rust validation core behind Pydantic, built with PyO3. · area: data-validation
- [Polars](https://github.com/pola-rs/polars) — Rust DataFrame library with Python bindings, built on Arrow. · area: databases-orms
- [Qdrant](https://github.com/qdrant/qdrant) — Rust vector database; payload indexes let tenant filters run during HNSW search rather than after. · area: databases-orms
- [LanceDB](https://github.com/lancedb/lancedb) — Rust-based embedded vector database and storage format. · area: databases-orms
- [Tokio](https://github.com/tokio-rs/tokio) — Async runtime (executor, I/O reactor, timers) for network I/O in inference servers. · area: runtime
- [Rayon](https://github.com/rayon-rs/rayon) — Data-parallelism library for CPU-heavy work like tokenisation, bridged to Tokio so async code never blocks. · area: runtime
- [PyO3](https://github.com/PyO3/pyo3) — Rust bindings for Python that let a hot path ship as a normal Python module; the lab cut a chunk plus top-k routine from 44 ms to 7.5 ms. · area: build-tooling
- [maturin](https://github.com/PyO3/maturin) — Builds and publishes PyO3 extensions as Python wheels. · area: build-tooling
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose paper, with Orca, shows scheduling (continuous batching, paged attention) matters more than kernel tuning. · area: ai-llm
- [PyTorch](https://pytorch.org) — Training and research framework; the post says not to rewrite training loops in Rust. · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — GPU kernel language that stays the place for custom kernel work. · area: ai-llm
- [CUTLASS](https://github.com/NVIDIA/cutlass) — NVIDIA's CUDA C++ templates for high-performance GPU kernels. · area: ai-llm
- [cudarc](https://github.com/coreylowman/cudarc) — Rust crate for launching CUDA kernels, though rarely used to write the best ones. · area: ai-llm
- [thiserror](https://github.com/dtolnay/thiserror) — Derive macro for typed error enums in Rust libraries. · area: utilities
- [anyhow](https://github.com/dtolnay/anyhow) — Error type with context for Rust applications and binaries. · area: utilities
- [Criterion](https://github.com/bheisler/criterion.rs) — Statistics-driven micro-benchmarking for Rust. · area: testing
- [Miri](https://github.com/rust-lang/miri) — Interpreter that detects undefined behaviour in unsafe Rust; suggested for CI. · area: testing
- [SmallVec](https://github.com/servo/rust-smallvec) — Vector that stores small arrays inline to avoid heap allocations in hot paths. · area: utilities
- [jemalloc](https://github.com/jemalloc/jemalloc) — Alternative allocator for multithreaded allocation-heavy services. · area: runtime
- [mimalloc](https://github.com/microsoft/mimalloc) — Microsoft's compact general-purpose allocator, the other option named. · area: runtime
- [numpy (Rust crate)](https://github.com/PyO3/rust-numpy) — PyO3 bindings that expose NumPy arrays to Rust as views without copying. · area: utilities
- [Candle](https://github.com/huggingface/candle) — Hugging Face's minimalist Rust ML framework for inference with small binaries. · area: ai-llm
- [Burn](https://github.com/tracel-ai/burn) — Rust deep learning framework focused on training and backend portability. · area: ai-llm
- [ort](https://github.com/pykeio/ort) — Rust bindings for ONNX Runtime to run exported models. · area: ai-llm
- [Apache Arrow](https://arrow.apache.org) — Columnar in-memory format for zero-copy exchange between Rust, Python and engines. · area: databases-orms
- [Apache Parquet](https://parquet.apache.org) — Columnar file format for storing pipeline output such as embeddings. · area: databases-orms
- [DataFusion](https://github.com/apache/datafusion) — Rust query engine built on Arrow. · area: databases-orms
- [Axum](https://github.com/tokio-rs/axum) — Rust web framework suggested for an OpenAI-compatible LLM gateway with SSE streaming. · area: web-frameworks
- [Tower](https://github.com/tower-rs/tower) — Middleware layers for auth, rate limits and timeouts in the gateway design. · area: http-networking
- [cargo-audit](https://github.com/rustsec/rustsec) — Checks Cargo dependencies against the RustSec advisory database in CI. · area: security
- [cargo-deny](https://github.com/EmbarkStudios/cargo-deny) — Lints dependency licences, sources and advisories in CI. · area: security
- [Apache Kafka](https://kafka.apache.org) — Event log in the embedding-pipeline question: commit offsets only after a durable Parquet write. · area: messaging-queues
- [Kubernetes](https://kubernetes.io) — Orchestrator whose terminationGracePeriodSeconds graceful shutdown must respect, and whose rollout settings matter for GPU fleets. · area: devops-infra

## Worth learning next

- Native addons for Node.js hot paths (napi-rs) as the JS equivalent of PyO3.
- Continuous batching and paged attention as used by vLLM.
- Kafka consumer patterns for at-least-once with idempotent sinks.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/why-rust-is-becoming-the-systems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a247f3bbf4e79e7)
