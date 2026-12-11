---
title: "How Pinterest Built LLM-Powered Search in 20 Languages With Minimal Training"
source: "ByteByteGo"
date: 2026-12-01
topic: ai-engineering
tags: [search, knowledge-distillation, relevance, case-study, embeddings]
link: "https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search"
---

## Summary

Pinterest wanted an explicit search relevance signal alongside engagement predictions, but running an LLM on every query-Pin pair at search time was too expensive. They fine-tuned an LLM cross-encoder as an offline "teacher" on human labels, used it to label billions of search-log pairs, and distilled that into a small feed-forward "student" model that scores results live.

## Key takeaways

- Relevance is a 5-level classification (L5 highly relevant to L1 highly irrelevant), distinct from engagement: a popular but off-intent result should rank lower.
- Visual content needs a text representation: titles/descriptions, linked-page text, BLIP synthetic image captions, board titles, and historically high-engagement query tokens. Richer text raised teacher accuracy from 45.7% (captions only) to 58%.
- Teacher = LLM cross-encoder (query and Pin text processed together) + MLP head, fine-tuned with cross-entropy; Llama-3-8B reached 60.2% vs 50.3% for an embedding-only baseline. QLoRA, mixed precision and gradient checkpointing cut training cost.
- The teacher produces soft labels (probabilities over levels) on search logs in many languages, combining distillation with semi-supervised learning; 30M teacher labels beat 300K human labels for the student (54.8% vs 48.4%).
- Student inputs: query features/embeddings (SearchSAGE), Pin embeddings (PinSAGE, visual), and pair features (BM25, text match, historical engagement); its score feeds the final ranker.
- Online A/B: +2.18% nDCG@20 and higher search fulfilment (+0.7% US, +2.0% non-US).

## Worth learning next

- Teacher/student distillation as a pattern for putting LLM judgment into a low-latency API path.
- Ranking metrics (nDCG, AUROC at thresholds) and hybrid lexical + embedding features for search in your own services.
