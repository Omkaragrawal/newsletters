---
title: "How Amazon Uses LLMs to Recommend Products"
source: "ByteByteGo"
date: 2026-04-27
topic: ai-engineering
tags: [knowledge-graphs, recommendation-systems, case-study, llm-distillation, caching, search]
link: "https://blog.bytebytego.com/p/how-amazon-uses-llms-to-recommend"
gmail_thread: "19dcf94d7516a875"
---

## Summary

A case study of COSMO, Amazon's commonsense knowledge graph that captures why people buy things, not just what products are. Amazon fed about 5 million query-purchase and co-purchase pairs from 18 categories into internally hosted OPT models to generate candidate explanations, then filtered them through rules, embedding similarity, 30,000 human annotations and a fine-tuned classifier. The result is a 6.3M-node, 29M-edge graph plus COSMO-LM, a smaller instruction-tuned LLaMA model that generates and scores knowledge for new queries. The post covers the two-tier cache serving design and the measured gains in search relevance, recommendations and navigation.

## Key takeaways

- Leverage human labels: 30,000 carefully sampled annotations trained a classifier that turned millions of noisy LLM generations into 29 million graph edges.
- Raw LLM output was mostly filler: only 35% of query-purchase explanations and 9% of co-purchase explanations were "typical"; explaining why two items go together is much harder than explaining one purchase.
- Filter in stages, each for a different failure: rules for incomplete or copied text, frequency plus entropy for generic phrases, embedding similarity to drop paraphrases, then humans and a classifier (0.5 plausibility cutoff).
- Distil the expensive pipeline: instruction-tuned LLaMA 7B/13B (COSMO-LM) both generates and judges knowledge across five tasks, replacing a 175B model plus a classifier.
- Serve with a two-tier async cache: pre-load answers for frequent yearly searches and batch-fill misses daily; this meets latency budgets but cannot react to intraday events like flash sales.
- Impact: a 0.7% sales lift and 8% more navigation engagement on about 10% of US traffic, worth hundreds of millions of dollars a year; Amazon chose precision over recall because bad commonsense in production is worse than gaps.

## Links

- [Building commonsense knowledge graphs to aid product recommendation (Amazon Science)](https://www.amazon.science/blog/building-commonsense-knowledge-graphs-to-aid-product-recommendation) — Amazon's blog post on why intent-based knowledge closes the gap between queries and product listings and how COSMO was built. (not read: fetch limit)
- [COSMO: a large-scale e-commerce common sense knowledge generation and serving system at Amazon](https://www.amazon.science/publications/cosmo-a-large-scale-e-commerce-common-sense-knowledge-generation-and-serving-system-at-amazon) — The SIGMOD paper with the generation pipeline, the 15 relation types, COSMO-LM and the offline and A/B results. (not read: fetch limit)

## Packages and tools

- [DeBERTa](https://github.com/microsoft/DeBERTa) — Encoder model fine-tuned to score plausibility and typicality of generated knowledge · area: ai-llm
- [Amazon SageMaker](https://aws.amazon.com/sagemaker/) — Hosts and refreshes COSMO-LM with daily session logs · area: ai-llm
- [ConceptNet](https://conceptnet.io/) — General commonsense knowledge base (8M nodes) that COSMO is compared against · area: ai-llm

## Worth learning next

- Knowledge-graph-augmented retrieval: storing triples and feeding them into a ranking or RAG step.
- Distilling a large-model pipeline into a small task-tuned model for production cost and latency.
- Two-tier caching for LLM outputs (pre-computed hot set plus batch-filled long tail) in a Node.js service.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-amazon-uses-llms-to-recommend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dcf94d7516a875)
