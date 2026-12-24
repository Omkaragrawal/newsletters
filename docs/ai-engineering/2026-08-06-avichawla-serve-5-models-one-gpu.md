---
title: "[Hands-on] How to Serve 5 Models On One GPU"
source: "Daily Dose of Data Science"
date: 2026-08-06
topic: ai-engineering
tags: [inference-serving, small-models, gpu, model-serving, multi-model, document-parsing]
link: "https://blog.dailydoseofds.com/p/hands-on-how-to-serve-5-models-on"
gmail_thread: "19fd3a79e53e534e"
---

## Summary

Pipelines are moving from one large model to several small specialised ones (parser, extractor, reranker, vision model, generator), but the inference bill often doesn't drop because each model gets its own serving stack and GPU. The post explains why both obvious layouts fail: one GPU per model leaves cards idle while a request moves through stages sequentially, and packing separate servers (vLLM, TEI, custom) onto one card means guessing memory splits that either starve a model or waste memory. It then shows the open-source Superlinked Inference Engine (SIE) running a five-stage flood-insurance claim review on one shared cluster through three primitives: `extract`, `score` and `generate`.

## Key takeaways

- GPUs are billed for the time you hold them, not compute seconds, so a dedicated GPU per small model in a sequential pipeline mostly pays for idle time; small extractors and rerankers use only a slice of a 24 GB L4.
- Co-locating independent servers fails on memory: vLLM's `--gpu-memory-utilization` defaults to 0.92 and other processes can't see it, so a fixed split either OOMs under a long document (taking neighbours down) or reserves idle memory.
- What a shared multi-model server needs: one API across model types, load-on-demand with LRU eviction, a single shared queue so scheduling sees all work, batching by estimated compute cost (not request count) to avoid padding waste, and per-model serving configs.
- The SIE flow: `extract` with docling (PDF to Markdown), GLiNER2 (label-driven field extraction) and Grounding DINO (zero-shot damage detection), `score` with bge-reranker-v2-m3 after a cheap keyword pre-filter, and `generate` with Qwen3.5-4B constrained to a JSON schema.
- Cross-encoder scores are logits, so only their order matters; pre-filter candidates by keyword overlap before reranking because each pair costs a full model pass.
- Moving to small models shifts cost from per-token API bills to rented GPUs; the saving only appears when models share hardware.

## Links

- [SIE on GitHub](https://github.com/superlinked/sie) — Superlinked's open-source inference engine that serves many model types (embeddings, rerankers, extraction, vision, generation) behind one API on a shared GPU pool, with Kubernetes and cloud deployment support. (not read: fetch limit)
- [SIE documentation](https://superlinked.com/docs) — Docs for the server, SDK and model catalogue. (not read: fetch limit)
- Full insurance-claim example and notebooks — The repository's notebooks for the five-stage pipeline shown in the post. (not read: fetch limit)

## Packages and tools

- [SIE (Superlinked Inference Engine)](https://github.com/superlinked/sie) — Open-source multi-model inference server with shared GPU pool, LRU model eviction, cost-aware batching and OpenAI-compatible endpoints; `pip install "sie-server[local]"` · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine; one instance claims most GPU memory by default · area: ai-llm
- [Text Embeddings Inference (TEI)](https://github.com/huggingface/text-embeddings-inference) — Hugging Face server for embedding and reranker models · area: ai-llm
- [Docling](https://github.com/docling-project/docling) — Document parser that turns PDFs into Markdown keeping tables and layout · area: ai-llm
- [GLiNER](https://github.com/urchade/GLiNER) — Named-entity extraction from labels given at request time · area: ai-llm
- [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) — Zero-shot, text-prompted object detection · area: ai-llm
- [bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) — Multilingual cross-encoder reranker · area: ai-llm
- [Qwen3.5](https://huggingface.co/Qwen) — Small open generative models used for the final JSON review · area: ai-llm
- [NVIDIA Triton Inference Server](https://github.com/triton-inference-server/server) — General model server mentioned as the do-it-yourself alternative · area: ai-llm

## Worth learning next

- GPU scheduling on Kubernetes (GPU sharing, MIG/time-slicing) versus an application-level multi-model server.
- Designing a document-processing pipeline in Node.js that calls one inference endpoint for parsing, extraction, reranking and generation.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-how-to-serve-5-models-on
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd3a79e53e534e)
