---
title: "Design a Recommendation Engine — Walkthrough"
source: "systemdr"
date: 2026-11-17
topic: system-design
tags: [recommendation-systems, vector-search, ann, system-design-interview]
link: "https://systemdr.systemdrd.com/p/design-a-recommendation-engine-walkthrough"
gmail_thread: "1a1e78f9eb11ca2c"
---

## Summary

A system design interview walkthrough for a recommendation engine. The email shows only the first step: collaborative filtering at scale with matrix factorisation, offline training and online approximate-nearest-neighbour lookup. The rest is behind a paid offer.

## Key takeaways

- Two different problems: collaborative filtering ("users like you liked X") needs the full user-item preference matrix; content-based filtering ("because you liked X") needs item embeddings. Production systems ensemble both.
- The user-item matrix is huge and sparse (e.g. 270M users x 10K titles, most users see <0.1% of the catalogue).
- ALS matrix factorisation produces ~128-dimensional user and item vectors whose dot product approximates interaction strength.
- Train ALS offline (daily/weekly) and store vectors in a feature store; it is too expensive for real time.
- Serve online with an ANN index (e.g. FAISS) over item vectors, returning top-K candidates in under ~50 ms.

## Links

- [Design a Recommendation Engine — Walkthrough](https://systemdr.systemdrd.com/p/design-a-recommendation-engine-walkthrough) — The post itself; its free part has no outbound reference links. It separates collaborative filtering from content-based filtering, sizes the sparse user-item matrix, and describes offline ALS training feeding an ANN index for online top-K retrieval; the rest is for paid subscribers.

## Packages and tools

- [FAISS](https://github.com/facebookresearch/faiss) — Meta's library for similarity search over dense vectors, used here as the ANN index over item vectors for fast top-K candidate lookup. · area: ai-llm

## Worth learning next

- Vector search options for a Node.js backend (pgvector, OpenSearch k-NN, managed vector DBs).
- Candidate generation vs ranking stages in recommendation pipelines.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-a-recommendation-engine-walkthrough
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e78f9eb11ca2c)
