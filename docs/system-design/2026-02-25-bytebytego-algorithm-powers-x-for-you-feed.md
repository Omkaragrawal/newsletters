---
title: "The Algorithm That Powers Your X (Twitter) Post"
source: "ByteByteGo"
date: 2026-02-25
topic: system-design
tags: [recommendation-systems, case-study, embeddings, kafka, ranking, pipelines]
link: "https://blog.bytebytego.com/p/the-algorithm-that-powers-your-x"
gmail_thread: "19c95a6c0f7c66e7"
---

## Summary

A walkthrough of the "For You" feed recommender that xAI open-sourced (Apache-2.0, about 63% Rust and 37% Python). Candidates come from two places, in-network posts from accounts you follow and out-of-network posts found by embedding similarity, and then go through hydration, filtering, multi-action scoring with a Grok-based transformer, selection and final safety checks. The post explains the four components (Home Mixer, Thunder, Phoenix, Candidate Pipeline), the step-by-step request flow and the design choices behind them.

## Key takeaways

- Split candidate sourcing: an in-memory store (Thunder) fed by Kafka post create/delete events answers in-network queries in sub-millisecond time and expires old posts by retention, while a two-tower model (user tower vs candidate tower, dot-product top-K) finds out-of-network posts.
- Score many actions, not one "relevance" number: the model predicts probabilities of like, reply, repost, click, dwell, follow and also not-interested, block, mute and report; final score = sum of weight × probability, with negative weights pushing likely-annoying posts down.
- Candidates attend only to the user context, never to other candidates in the batch, so a post's score doesn't depend on its batch neighbours and can be cached.
- A generic pipeline framework with traits for Source, Hydrator, Filter, Scorer, Selector and SideEffect separates execution (parallelism, error handling) from business logic, so new sources, filters or models plug in without rewrites.
- Order of operations matters: cheap pre-scoring filters (duplicates, too old, own posts, blocked/muted authors and keywords, already seen) run before the expensive model; post-selection filters handle deletions, spam, graphic content and reply-thread dedup.
- Learned signals replaced almost all hand-crafted rules (post length, hashtags, time of day), simplifying data pipelines; extra scorers then add author diversity and adjust out-of-network scores.

## Links

- [X For You Feed Algorithm (xai-org/x-algorithm)](https://github.com/xai-org/x-algorithm) — The open-sourced repo the article is based on, with Home Mixer (gRPC ScoredPostsService orchestration), Thunder, Phoenix and the candidate-pipeline framework. (not read: fetch limit)
- Transformers Architecture and Introduction to Grok — the two other references in the email were tracking redirects that could not be resolved and are omitted.

## Packages and tools

- [x-algorithm](https://github.com/xai-org/x-algorithm) — xAI's open-source For You feed recommender (Rust + Python, Apache-2.0). · area: ai-llm
- [Grok-1](https://github.com/xai-org/grok-1) — xAI's open-weights model whose transformer code was ported for ranking. · area: ai-llm
- [Apache Kafka](https://kafka.apache.org) — Event stream that feeds post creation and deletion into Thunder. · area: messaging-queues
- [gRPC](https://grpc.io) — RPC framework used for Home Mixer's ScoredPostsService endpoint. · area: http-networking

## Worth learning next

- Two-tower retrieval and approximate nearest-neighbour search for candidate generation.
- Designing a staged pipeline (source, hydrate, filter, score, select) in Node.js with parallel independent stages and per-stage error handling.
- Kafka-fed in-memory read models with retention-based expiry.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-algorithm-that-powers-your-x
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c95a6c0f7c66e7)
