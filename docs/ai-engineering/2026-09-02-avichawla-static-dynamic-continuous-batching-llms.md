---
title: "Static vs. Dynamic vs. Continuous Batching in LLMs, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-09-02
topic: ai-engineering
tags: [batching, llm-serving, vllm, kv-cache, rag]
link: "https://blog.dailydoseofds.com/p/static-vs-dynamic-vs-continuous-batching"
gmail_thread: "1a05ed063c93e5b6"
---

## Summary

Explains why LLM serving batches requests (decoding is bound by reading weights from memory, so many sequences can share one weight read) and why classic batching breaks for autoregressive models whose output lengths are unknown. It compares static batching (fixed batch, waits for the slowest member), dynamic batching (fires on size or a timer) and continuous batching (rebuilds the batch at every forward pass), then covers chunked prefill to stop long prompts from stalling active decodes. A sponsored opener poses an interview question on why a RAG chatbot forgets context once deployed behind a load balancer with three replicas.

## Key takeaways

- Decoding one token reads every weight from memory; an A100 does about 312 TFLOPs of BF16 but moves only about 2 TB/s, so a batch of 60 costs about the same weight read as a batch of 1 until you hit the compute-bound bend.
- Static batching is fine for fixed-size outputs (classification, embeddings, scoring) but wastes GPU slots and adds latency when output lengths vary; Anyscale measured roughly 81 tokens/s for static versus about 10x more for continuous on OPT-13B.
- Dynamic batching (for example Triton's `preferred_batch_size` plus `max_queue_delay_microseconds`) shortens the wait to enter a batch, not the wait for stragglers.
- Continuous (iteration-level) batching lets finished sequences leave and queued ones join on the next pass; its limit is KV cache memory, and when it runs out the scheduler evicts and later recomputes a request's prefill.
- Chunked prefill splits a long prompt into token chunks across iterations so decodes keep flowing; smaller chunks smooth inter-token latency, larger chunks improve time to first token. vLLM caps it with `--max-num-batched-tokens`, SGLang with `--chunked-prefill-size`.
- A RAG app that works locally fails with replicas because the vector index, chat history and documents live in one process; move them to shared stores (pgvector in Postgres, a checkpoint store for conversation state, object storage for documents).

## Links

- [Static vs. Dynamic vs. Continuous Batching in LLMs](https://blog.dailydoseofds.com/p/static-vs-dynamic-vs-continuous-batching) — The article on the web. Its links to the sponsor's reference repos and to the newsletter's GPU explainer are tracking redirects that could not be resolved (not read: from issue text).

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with continuous batching and chunked prefill on by default in V1 · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine with continuous batching and configurable chunked prefill · area: ai-llm
- [Text Generation Inference](https://github.com/huggingface/text-generation-inference) — Hugging Face's serving engine with continuous batching · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's engine; calls it in-flight batching · area: ai-llm
- [LMDeploy](https://github.com/InternLM/lmdeploy) — Serving toolkit; calls it persistent batching · area: ai-llm
- [Triton Inference Server](https://github.com/triton-inference-server/server) — Model server with dynamic batching for fixed-output models · area: ai-llm
- [pgvector](https://github.com/pgvector/pgvector) — Vector search inside Postgres, suggested for a shared RAG index · area: databases-orms
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework that checkpoints conversation state to Postgres · area: ai-llm

## Worth learning next

- Measure the memory-bound to compute-bound bend for a model on your GPU with vLLM's benchmark scripts.
- Stateless replicas for LLM apps on Kubernetes: shared vector store, external session state, object storage for ingestion.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/static-vs-dynamic-vs-continuous-batching
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05ed063c93e5b6)
