---
title: "How Snapchat Serves a Billion Predictions Per Second"
source: "ByteByteGo"
date: 2026-05-19
topic: system-design
tags: [ml-platform, recommendation-systems, feature-store, case-study, scalability, latency]
link: "https://blog.bytebytego.com/p/how-snapchat-serves-a-billion-predictions"
gmail_thread: "19e40e23aa38099f"
---

## Summary

A walkthrough of Bento, Snap's ML platform that ranks Discover and Spotlight content, ads, friend suggestions and AR lenses for about 474 million daily users inside a roughly 100 ms budget. The core observation is that ranking requests are asymmetric: one request fans out into hundreds or thousands of (user, candidate) scores before collapsing into a short ranked list, and nearly every design choice exists to absorb that fan-out. The post covers the layered training pipeline (shared TensorFlow/Keras core, user model code, YAML config, Kubeflow orchestration), the offline/online feature store split kept in sync by a Spark platform called Robusta, two strategies for feature fan-out, inference-cost tricks, and the feedback loop that retrains models continuously.

## Key takeaways

- At scale the boring plumbing dominates cost: moving features as raw bytes and deserialising only inside the inference engine (plus Protobuf tuning) gave Snap 2x lower latency and 10x cheaper data-plane costs, with no change to the model.
- Split recommendation models by resource: dense matrix maths on GPU, embedding lookups and feature parsing on CPU; the export step produces a hardware-specific graph instead of running both on one device.
- Two answers to fan-out: collocate the whole document-feature corpus in memory on every inference host (one remote user lookup per request, expensive memory but no network fan-out), or, when the corpus is too big, a Retrieval service that does ANN, inverted and forward index lookups in one pass and returns pre-hydrated candidates.
- Train/serve skew is the central operational risk: features live in Apache Iceberg offline and a key-value store online (800 TB, 1 TB/s of reads); Robusta computes windowed aggregates over 10 trillion events a day and writes both, and a monitor recomputes predictions offline to compare with what was served.
- Two-stage pipeline: cheap retrieval models cut millions of items to hundreds, heavy ranking models score them; for ads an auction picks the winner and user reactions flow back into training data.
- Deployment uses a Kubernetes-style reconcile loop (desired state vs running state), which let the platform absorb 20x model growth and 40x training data growth in two years.

## Links

- [Introducing Bento, Snap's ML Platform](https://eng.snap.com/introducing-bento) — Snap Engineering's original post (January 2025) that this article is based on, with the platform's architecture and scale figures. (not read: fetch limit)

## Packages and tools

- [Kubeflow](https://github.com/kubeflow/kubeflow) — Open-source ML pipeline orchestrator; Bento uses it to run data generation, training, evaluation and export. · area: devops-infra
- [Apache Iceberg](https://github.com/apache/iceberg) — Open table format for large analytic datasets; Snap's offline feature store. · area: databases-orms
- [Apache Spark](https://github.com/apache/spark) — Distributed data processing engine under Snap's Robusta feature platform. · area: databases-orms
- [TensorFlow](https://github.com/tensorflow/tensorflow) — ML framework; Bento's shared training core is built on TensorFlow and Keras. · area: ai-llm
- [Protocol Buffers](https://github.com/protocolbuffers/protobuf) — Binary serialisation format; custom Protobuf optimisations were part of the 2x latency win. · area: http-networking

## Worth learning next

- Feature stores and train/serve skew: how to compute a feature once and serve it consistently online and offline.
- Approximate nearest neighbour search (HNSW, IVF) for the retrieval stage of recommendation systems.
- Measuring serialisation cost in your own Node.js services (JSON vs Protobuf vs raw buffers) before optimising business logic.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-snapchat-serves-a-billion-predictions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e40e23aa38099f)
