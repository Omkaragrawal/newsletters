---
title: "Day 78: Build a Machine Learning Pipeline for Log Classification"
source: "System Design Course from Systemdr"
date: 2026-09-29
topic: devops-observability
tags: [logging, ml-inference, feature-store, drift-detection, spring-boot]
link: "https://sdcourse.substack.com/p/day-78-build-a-machine-learning-pipeline"
gmail_thread: "1a0ec75d06c5581d"
---

## Summary

A course lesson on classifying logs in real time by severity and category (security, performance, business, infrastructure) to route them to the right team quickly. The planned build: a feature extraction service (TF-IDF plus regex heuristics), a Spring Boot model-serving service with Redis-cached predictions and Kafka-driven async classification, and a PostgreSQL feedback store for retraining. The email covers the goals and the feature-engineering section before cutting off (free preview only).

## Key takeaways

- The hard target is throughput with bounded latency (the lesson aims at 50k logs/s under 10 ms p99), which drives batch vs stream inference and embedded vs external model choices.
- Precompute the TF-IDF vocabulary offline and apply it as a capped lookup at inference time instead of computing over the corpus.
- Cheap hand-made features (status codes, stack-trace depth, known error keywords like `ECONNREFUSED` or `OutOfMemoryError`) are fast and interpretable.
- Treat features as data: keep vocabulary and normalisation stats in a shared store such as Redis so they can be updated without redeploying.
- Heuristic features break when log formats change; monitor input distributions for drift (KL divergence or Population Stability Index).

## Links

- [Day 78: Build a Machine Learning Pipeline for Log Classification](https://sdcourse.substack.com/p/day-78-build-a-machine-learning-pipeline) — the full lesson with serving, caching and feedback loop.

## Worth learning next

- Structured logging so classification needs fewer heuristics.
- Population Stability Index for monitoring feature drift.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-78-build-a-machine-learning-pipeline
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ec75d06c5581d)
