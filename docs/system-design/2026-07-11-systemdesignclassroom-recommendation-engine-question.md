---
title: "How to Survive the Recommendation Engine Question"
source: "System Design Classroom"
date: 2026-07-11
topic: system-design
tags: [recommendation-systems, system-design-interview, feature-store, ann-search, fallbacks, cold-start]
link: "https://newsletter.systemdesignclassroom.com/p/how-to-survive-the-recommendation"
gmail_thread: "19f50f6e62cd3bfe"
---

## Summary

Raul Junco argues that the recommendation engine interview question is an architecture question, not an algorithm one. The design that wins splits generation (events, features, candidate generation, ranking) from serving (reading a prepared list, applying final filters, falling back). He walks through each stage, the freshness problem that precomputation creates, keying strategies, fallbacks for cold starts, and what to monitor, and closes with a script for answering in an interview.

## Key takeaways

- Separate generation from serving: generation can be heavy (batch, streaming, vector search, models); serving should be a key lookup plus final checks, never a live join across users, orders and products.
- Not "batch vs real time" but layered freshness: long-term taste from batch jobs, session intent from streaming within seconds or minutes, and inventory, already-bought and policy rules applied at serving time.
- Candidate generation optimises recall (millions down to hundreds or thousands from several sources, such as two-tower embeddings with ANN, collaborative filtering, trending and editorial); ranking optimises precision with GBDTs or neural rankers rather than a linear score.
- Reserve slots for exploration (epsilon-greedy, Thompson sampling, UCB) to avoid a feedback loop that only shows what the user already clicked; re-rank with MMR to cut near-duplicates.
- Store more than you return (for example top 200, serve 20) so serving filters don't empty the list; on a cache miss return a stale or trending fallback and regenerate asynchronously: a miss should degrade quality, not availability.
- Key choice is a serving strategy: per-user lists personalise best but cost most; item, category, region and anonymous-session keys are reused across many users and make good fallbacks.
- A feature store keeps offline (training) and online (serving) features identical to prevent training-serving skew.
- Monitor generation freshness, fallback rate and empty-result rate, not just API errors; a rising fallback rate usually means something upstream broke while the API still returns 200.

## Packages and tools

- [Feast](https://github.com/feast-dev/feast) — Open-source feature store with offline and online stores. · area: ai-llm
- [Tecton](https://www.tecton.ai/) — Managed feature platform. · area: ai-llm
- [Hopsworks](https://www.hopsworks.ai/) — Feature store and ML platform. · area: ai-llm
- [FAISS](https://github.com/facebookresearch/faiss) — Library for approximate nearest neighbour search over embeddings. · area: ai-llm
- [ScaNN](https://github.com/google-research/google-research/tree/master/scann) — Google's ANN search library. · area: ai-llm
- [Redis](https://redis.io/) — Low-latency key-value store named for serving prepared recommendation lists. · area: databases-orms
- [Coder](https://coder.com/) — Self-hosted dev environments; the sponsor slot pitches running coding agents on your own infrastructure. · area: devops-infra

## Worth learning next

- Build a toy two-stage recommender in Node.js: Kafka events into a feature job, lists written to Redis, and an API with a fallback chain.
- Training-serving skew and how feature stores prevent it.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/how-to-survive-the-recommendation
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f50f6e62cd3bfe)
