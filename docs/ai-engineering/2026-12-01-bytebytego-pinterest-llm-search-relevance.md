---
title: "How Pinterest Built LLM-Powered Search in 20 Languages With Minimal Training"
source: "ByteByteGo"
date: 2026-12-01
topic: ai-engineering
tags: [search, knowledge-distillation, relevance, case-study, embeddings]
link: "https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search"
gmail_thread: "1a232744f295c51d"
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

## Links

- [Improving Pinterest Search Relevance Using Large Language Models](https://medium.com/pinterest-engineering/improving-pinterest-search-relevance-using-large-language-models-4cd938d4e892) — Pinterest Engineering's write-up of a fine-tuned LLM cross-encoder (Llama-3-8B did best offline) that scores Pin relevance on a five-level scale from enriched text features, then distills it into a lightweight student model for real-time serving; online tests showed about a 2.18% relevance gain and better search fulfilment.
- [Improving Pinterest Search Relevance Using Large Language Models (arXiv)](https://arxiv.org/abs/2410.17152) — The Pinterest research paper behind the post: it feeds the relevance model text such as generated image captions, link text, engaged queries, board titles and Pin descriptions, uses semi-supervised labelling and multilingual LLMs to widen coverage, and serves distilled models in real time.

## Packages and tools

- [BLIP](https://github.com/salesforce/BLIP) — Salesforce image-captioning model used to generate synthetic captions for Pin images. · area: ai-llm
- [Llama 3](https://www.llama.com) — Meta's open-weight model family; the 8B version was the strongest teacher backbone in Pinterest's experiments. · area: ai-llm
- [QLoRA](https://github.com/artidoro/qlora) — Fine-tuning method that trains small adapters on top of quantised weights, used to cut the teacher's training cost. · area: ai-llm

## Worth learning next

- Teacher/student distillation as a pattern for putting LLM judgment into a low-latency API path.
- Ranking metrics (nDCG, AUROC at thresholds) and hybrid lexical + embedding features for search in your own services.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-pinterest-built-llm-powered-search
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a232744f295c51d)
