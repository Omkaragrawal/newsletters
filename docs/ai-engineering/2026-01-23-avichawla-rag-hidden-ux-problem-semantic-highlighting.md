---
title: "Your RAG System Has a Hidden UX Problem"
source: "Daily Dose of Data Science"
date: 2026-01-23
topic: ai-engineering
tags: [rag, retrieval, semantic-highlighting, distillation, vector-search]
link: "https://blog.dailydoseofds.com/p/your-rag-system-has-a-hidden-ux-problem"
gmail_thread: "19be71cccc8fdfb8"
---

## Summary

RAG retrieval is semantic, but most systems still highlight results with keyword matching, so a document retrieved for "iPhone performance" that talks about the A15 Bionic chip and benchmark scores shows no highlights at all. The mismatch erodes user trust and makes it hard for developers to tell bad retrieval from bad highlighting, and it gets worse with agents, whose derived queries rarely share words with the useful sentences. The issue walks through Zilliz's open-source semantic highlighting model: why an LLM call per highlight is too slow and costly, how existing models fall short, how the new one was trained by distillation, and its benchmark results.

## Key takeaways

- If retrieval is semantic, highlighting should be too: keyword highlighting marks generic overlaps like "2024" or "sales data" and misses the sentences that actually answer the query.
- Don't use a large LLM to pick highlight spans: it runs on every query across many documents and needs millisecond latency, so a small specialised model is the right tool.
- Training recipe: Qwen3 8B generated highlight spans plus its reasoning (the reasoning acted as a quality check), low-quality samples were filtered, and the labels were distilled into a 0.6B BGE-M3 reranker; over 1M bilingual samples, about 5 hours on 8x A100.
- Reported F1: 0.78 on MultiSpanQA and 0.67 on WikiText-2 in English, 0.75 and 0.60 in Chinese; the OpenSearch highlighter scores 0.79 in-domain but drops to 0.37 out of domain, so always check out-of-domain numbers.
- Alternatives fall short on production needs: opensearch-semantic-highlighter (512 tokens, English only), Provence/XProvence (built for pruning, non-commercial licence), Open Provence (English and Japanese only); the Zilliz model has an 8K context and an MIT licence.
- Semantic models avoid keyword traps: for "Who wrote the film?", a keyword-biased scorer favours a sentence saying Euripides wrote the source play over the one naming the screenwriters.

## Links

- [We Trained and Open-Sourced a Bilingual Semantic Highlighting Model for Production RAG and AI Search](https://milvus.io/blog/zilliz-trained-and-open-sourced-bilingual-semantic-highlighting-model-for-production-ai.md) — Zilliz's write-up of the model the issue covers: the keyword-highlighting gap, LLM-labelled training data distilled into a small reranker, and English/Chinese benchmark results. (not read: fetch limit)
- [Zilliz semantic highlight model (Hugging Face blog)](https://huggingface.co/blog/zilliz/zilliz-semantic-highlight-model) — Where the open-source model is published for trying it out; per the issue it is MIT licensed and is being built into Milvus as a native Semantic Highlighting API. (not read: fetch limit)

## Packages and tools

- [Zilliz semantic highlighting model](https://huggingface.co/blog/zilliz/zilliz-semantic-highlight-model) — 0.6B bilingual (English/Chinese) span-highlighting model, 8K context, MIT licence, millisecond inference. · area: ai-llm
- [Milvus](https://github.com/milvus-io/milvus) — Open-source vector database; adding a native Semantic Highlighting API built on the model. · area: databases-orms
- [BGE-M3](https://huggingface.co/BAAI/bge-m3) — Multilingual embedding/reranker family; the 0.6B reranker is the base the model was distilled into. · area: ai-llm
- [Qwen3](https://github.com/QwenLM/Qwen3) — Open LLM family; the 8B model generated the training labels with reasoning. · area: ai-llm
- [opensearch-semantic-highlighter](https://opensearch.org/) — OpenSearch's sentence highlighting model; 512-token limit and weak out-of-domain F1 (0.72 to 0.46). · area: ai-llm
- [Provence / XProvence](https://huggingface.co/naver/provence-reranker-debertav3-v1) — Context-pruning models for RAG; noisy as highlighters and under a non-commercial CC BY-NC licence. · area: ai-llm

## Worth learning next

- Distilling an LLM labeller into a small classifier or reranker for latency-critical steps in a RAG pipeline.
- Hybrid retrieval (BM25 plus vectors) in Postgres with pgvector, and how reranking fits after it.
- Measuring RAG UX: span-level precision/recall and out-of-domain evaluation sets.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/your-rag-system-has-a-hidden-ux-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be71cccc8fdfb8)
