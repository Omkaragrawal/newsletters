---
title: "How Vector Database Search Billions of Vectors in Milliseconds"
source: "The System Design Newsletter"
date: 2026-10-04
topic: ai-engineering
tags: [vector-search, hnsw, approximate-nearest-neighbor, rag, quantization]
link: "https://newsletter.systemdesign.one/p/hnsw-vector-search-explained"
gmail_thread: "1a106a269b7b4633"
---

## Summary

A guest post explaining HNSW (Hierarchical Navigable Small World), the graph index behind most vector databases, using a Shazam-style "find similar songs among 100 million in under 50 ms" example. It covers similarity metrics, exact vs approximate search, the layered graph and how it is built, the three parameters engineers tune, memory cost and compression, and when HNSW is the wrong choice. A sponsor slot opens the email.

## Key takeaways

- HNSW does not make 100 million comparisons faster; it avoids them, searching a sparse top layer for the right neighbourhood and dropping through denser layers to a local search on layer 0.
- Each new vector gets a random maximum layer from a decaying distribution (like a skip list), and a neighbour-selection heuristic keeps links diverse rather than just the M closest.
- Three knobs: `M` (links per node: recall vs memory), `efConstruction` (build-time candidate set: graph quality vs indexing time), `efSearch` (query-time candidates: recall vs latency; the example shows 50 gives about 92% recall at 8 ms and 200 about 98% at 20 ms). Measure with recall@k.
- Pick the metric to match the embedding model: cosine for text (ignores length), dot product for recommendations, L2 for images.
- The graph lives in RAM, so pair HNSW with scalar quantisation (float32 to int8, about 75% less memory) or product quantisation for billion-scale indexes, accepting a little precision loss.
- Avoid HNSW when memory is tight, data changes constantly, or you need exact nearest neighbours.

## Worth learning next

- Tuning pgvector HNSW (`m`, `ef_construction`, `hnsw.ef_search`) and measuring recall@k
- Filtered vector search and its effect on HNSW recall

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/hnsw-vector-search-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a106a269b7b4633)
