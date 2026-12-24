---
title: "Why DoorDash, Instacart, and Uber Eats Integrated LLMs Into Search Three Different Ways"
source: "ByteByteGo"
date: 2026-07-28
topic: ai-engineering
tags: [search, embeddings, knowledge-graph, fine-tuning, vector-search, case-study]
link: "https://blog.bytebytego.com/p/why-doordash-instacart-and-uber-eats"
gmail_thread: "19fa962738bf283f"
---

## Summary

Three food-delivery companies rebuilt search around LLMs at about the same time and shipped very different designs. DoorDash keeps a classical, knowledge-graph-driven runtime and uses LLMs offline to enrich the graph and online only to parse queries into graph concepts. Instacart puts LLMs in the query-understanding layer, with cached RAG outputs for head queries and a fine-tuned Llama-3-8B for the long tail. Uber Eats made a fine-tuned Qwen the embedding backbone of a two-tower retrieval system across all verticals and languages. The article argues the deciding factor was each company's existing infrastructure, not the model.

## Key takeaways

- Ask "how deep in the runtime should the LLM sit?" before "which LLM?": the existing stack (a knowledge graph, many small query models, or two-tower embeddings) decided each company's answer.
- DoorDash inverts RAG as a guardrail: for each query segment, ANN retrieves the top 100 taxonomy concepts and the LLM must choose from that list, so it never invents labels; dietary constraints become hard filters, flavours soft ranking signals (about 30% more dish-carousel triggers).
- Instacart splits by traffic: head queries go through an offline RAG-plus-cache pipeline, tail queries to a real-time fine-tuned Llama-3-8B kept under 300 ms (adapter merging, H100s, autoscaling); rewrite coverage rose from 50% to over 95% at 90%+ precision, and tail-query complaints halved.
- General world knowledge can be wrong for your users: an off-the-shelf model mapped "protein" to chicken and tofu, while Instacart users mean bars and powders; domain context must come in through RAG, fine-tuning or both.
- Uber Eats serves Matryoshka embeddings truncated from 1,536 to 256 dimensions with under 0.3% recall loss, int7 scalar quantisation halves latency again, and pre-filters (hexagon, city, fulfilment type) shrink the ANN candidate set; MRL cut storage nearly 50%.
- Similarity search breaks hard constraints ("vegan chicken sandwich" can match a chicken sandwich), so production systems keep explicit filters and guardrails beside embeddings.
- All three remain hybrid: classical retrieval, graphs and ANN indexes still do most of the work.

## Links

- [Evolution and scale of Uber's delivery search platform](https://www.uber.com/blog/evolution-and-scale-of-ubers-delivery-search-platform/) — Uber's multilingual semantic search: a two-tower model on a Qwen backbone served from Lucene vector indexes, with tuned search parameters, quantisation and smaller embeddings to control cost and latency.
- [Scaling multilingual semantic search in Uber Eats delivery](https://arxiv.org/abs/2603.06586) — Paper behind Uber's unified cross-vertical, cross-language embedding retrieval. (not read: fetch limit)
- [How DoorDash leverages LLMs for better search retrieval](https://careersatdoordash.com/blog/how-doordash-leverages-llms-for-better-search-retrieval/) — DoorDash segments queries with LLMs and links segments to knowledge-graph concepts from a controlled vocabulary to limit hallucination; with hybrid retrieval, dish-carousel triggers rose about 30% and whole-page relevance for dish queries over 2%.
- [Building DoorDash's product knowledge graph with large language models](https://careersatdoordash.com/blog/building-doordashs-product-knowledge-graph-with-large-language-models/) — Using LLMs offline to extract item attributes from SKU data into the graph. (not read: fetch limit)
- [Building the Intent Engine: how Instacart is revamping query understanding with LLMs](https://www.instacart.com/company/tech-innovation/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms) — Instacart's consolidation of query classification, rewrites and tagging under an LLM strategy. (not read: failed)
- [Supercharging discovery in search with LLMs](https://tech.instacart.com/supercharging-discovery-in-search-with-llms-556c585d4720) — Instacart's earlier write-up on LLM-generated search content and discovery. (not read: fetch limit)

## Packages and tools

- [Llama 3](https://github.com/meta-llama/llama3) — Instacart fine-tunes Llama-3-8B for real-time tail-query understanding. · area: ai-llm
- [Qwen](https://github.com/QwenLM/Qwen3) — Uber Eats fine-tunes Qwen as the embedding backbone for both towers. · area: ai-llm
- [FastText](https://github.com/facebookresearch/fastText) — Instacart's previous query category classifier. · area: ai-llm
- [Apache Lucene](https://lucene.apache.org/) — Search library with HNSW vector indexes used by Uber. · area: databases-orms

## Worth learning next

- Two-tower retrieval, HNSW indexes, Matryoshka embeddings and scalar quantisation for vector search cost control.
- Head vs tail caching strategy for expensive LLM calls behind an API.
- Constrained generation: making an LLM choose from a retrieved candidate list instead of generating free text.

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-doordash-instacart-and-uber-eats
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa962738bf283f)
