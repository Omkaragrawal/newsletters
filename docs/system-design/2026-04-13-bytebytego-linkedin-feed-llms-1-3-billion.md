---
title: "How LinkedIn Feed Uses LLMs to Serve 1.3 Billion Users"
source: "ByteByteGo"
date: 2026-04-13
topic: system-design
tags: [recommendation-systems, news-feed, embeddings, retrieval, transformers, case-study]
link: "https://blog.bytebytego.com/p/how-linkedin-feed-uses-llms-to-serve"
gmail_thread: "19d877ce9812df6e"
---

## Summary

LinkedIn's Feed used to pull candidates from five separate retrieval systems (chronological network activity, regional trending, collaborative filtering, industry pipelines and several embedding retrievers), each with its own team and infrastructure, so improving one often hurt another. The team replaced them all with one dual-encoder retrieval model built on an LLM that embeds members and posts into the same space and finds candidates by nearest-neighbour search in under 50 ms. This article walks through how they turned structured data into prompts, why fewer but cleaner training sequences worked better, the sequential Generative Recommender used for ranking, and the GPU training and serving infrastructure that made it affordable.

## Key takeaways

- LLMs do not understand magnitude in raw numbers: feeding "views:12345" gave a near-zero (-0.004) correlation between popularity and embedding similarity; converting counts to percentile buckets in special tokens (`<view_percentile>71</view_percentile>`) raised that correlation 30x and Recall@10 by 15%.
- Train only on positively engaged items: dropping scrolled-past posts from the history cut memory per sequence by 37%, fit 40% more sequences per batch and made training 2.6x faster, while improving quality, because skipped posts are ambiguous signal and attention cost grows quadratically with context.
- Mix easy negatives (random unseen posts) with hard negatives (shown but not engaged); adding just two hard negatives per member improved recall by 3.6%.
- A single retriever gives the ranker a coherent candidate set and uses the LLM's world knowledge for cold start (a profile headline is enough to infer interests), but trades away the resilience of several independent sources and costs more than lightweight embeddings.
- The Generative Recommender ranks with a causal transformer over 1,000+ past interactions; "late fusion" concatenates count and affinity features after the transformer instead of paying quadratic attention cost for them.
- Serving tricks: compute the user's history once and score all candidates in parallel with custom attention masks (shared context batching), a Multi-gate Mixture-of-Experts head for clicks/likes/comments/shares, CPU feature processing split from GPU inference, and a custom Flash Attention variant 2x faster than PyTorch's.
- Freshness comes from three continuous pipelines (capture activity, regenerate embeddings on LLM inference servers, ingest into a GPU index) that keep the system current within minutes.

## Links

- Engineering the next generation of LinkedIn's Feed (LinkedIn Engineering) — The source post: LinkedIn's own account of unifying feed retrieval on LLM embeddings and moving ranking to a sequential transformer on GPUs (not read: failed; the email only had a tracking link and no clean URL was found).

## Packages and tools

- [PyTorch](https://github.com/pytorch/pytorch) — Deep learning framework whose standard attention LinkedIn's custom kernel outperformed by 2x · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fast exact attention kernels; LinkedIn built a custom variant (GRMIS) for its recommender · area: ai-llm

## Worth learning next

- Two-tower (dual-encoder) retrieval with approximate nearest-neighbour indexes, and how to keep the index fresh with streaming pipelines (Kafka-fed embedding updates).
- Hard-negative mining and contrastive loss for retrieval models.
- Multi-task ranking heads (MMoE) and sequential recommenders.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-linkedin-feed-uses-llms-to-serve
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d877ce9812df6e)
