---
title: "Why Small Models Alone Don't Reduce Inference Costs"
source: "Daily Dose of Data Science"
date: 2026-07-16
topic: ai-engineering
tags: [small-language-models, inference-serving, gpu, vllm, ai-costs]
link: "https://blog.dailydoseofds.com/p/why-small-models-alone-dont-reduce"
gmail_thread: "19f678582767cfe1"
---

## Summary

Swapping a frontier model for several small task-specific models (embedding, reranking, OCR, extraction, safety, generation) only saves money if those models share GPUs. Standard servers like vLLM and TEI assume one model per process and pre-allocate memory, so teams end up with one GPU per model. The post looks at managed APIs, serverless GPUs and self-hosting, lists what a multi-model serving stack needs, and walks through the open-source Superlinked Inference Engine (SIE) with a four-call Python pipeline.

## Key takeaways

- GPU rental is billed by wall-clock time, not work done: four small models on four cards can drop to one card and cut the bill by about 75% if one card can carry all the traffic.
- vLLM's `--gpu-memory-utilization` defaults to 0.9 and is per instance, blind to other instances; two on one card need about 0.5 each set by hand, and a spike in one can take down every model on the card.
- Managed APIs scale cost linearly and can't host your fine-tunes; serverless GPUs cold-start in seconds (bad for a reranker mid-request), and keeping them warm brings back idle cost. Self-hosting on rented GPUs is where most serious teams land.
- A good multi-model server holds all models in one process, owns the card's memory, loads models on demand and evicts least recently used ones, and batches by compute cost (similar lengths, pad only to the batch's longest item) from one shared queue that workers pull from.
- Public vLLM issues report embedding models reserving about 80% of card memory while utilisation stays under 40%, which load-and-evict serving avoids.
- SIE exposes four calls (encode, score, extract, generate) for embeddings, cross-encoder reranking, GLiNER-style extraction and SGLang-backed generation, with 85+ pre-tuned model configs; the first three run on CPU for local testing.

## Links

- [superlinked/sie on GitHub](https://github.com/superlinked/sie) — The open-source Superlinked Inference Engine: one server and client for embedding, reranking, extraction and generation models on shared GPUs, with a gateway, autoscaling, dashboards and Terraform for AWS or GCP. (not read: fetch limit)

## Packages and tools

- [SIE (Superlinked Inference Engine)](https://github.com/superlinked/sie) — Multi-model inference server with encode/score/extract/generate APIs, LRU model eviction and cost-based batching; `pip install "sie-server[local]"`. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine built around one model per instance; pre-allocates 90% of GPU memory by default. · area: ai-llm
- [Text Embeddings Inference (TEI)](https://github.com/huggingface/text-embeddings-inference) — Hugging Face's embedding and reranking server; one `--model-id` per process. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving runtime SIE uses for generation; GPU only. · area: ai-llm
- [Triton Inference Server](https://github.com/triton-inference-server/server) — NVIDIA's model server; each model needs hand tuning of batch size, precision and memory. · area: ai-llm
- [Docling](https://github.com/docling-project/docling) — Document parsing to clean text and structure. · area: ai-llm
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) — OCR toolkit for documents and images. · area: ai-llm
- [GLiNER](https://github.com/urchade/GLiNER) — Small named-entity extraction model that takes arbitrary labels at inference time. · area: ai-llm
- [sentence-transformers](https://github.com/UKPLab/sentence-transformers) — Embedding and cross-encoder models (all-MiniLM-L6-v2, ms-marco-MiniLM-L-6-v2 used in the demo). · area: ai-llm
- [Qdrant](https://github.com/qdrant/qdrant) — Vector database with an SIE integration. · area: databases-orms
- [Chroma](https://github.com/chroma-core/chroma) — Embedding database with an SIE integration. · area: databases-orms
- [Weaviate](https://github.com/weaviate/weaviate) — Vector database with an SIE integration. · area: databases-orms
- [LanceDB](https://github.com/lancedb/lancedb) — Embedded vector database with an SIE integration. · area: databases-orms

## Worth learning next

- Measure GPU memory versus utilisation for an embedding model under vLLM or TEI on your own workload.
- Padding-aware and length-bucketed batching for encoder models.
- Cost model for a RAG pipeline: per-token API versus self-hosted shared GPUs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-small-models-alone-dont-reduce
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f678582767cfe1)
