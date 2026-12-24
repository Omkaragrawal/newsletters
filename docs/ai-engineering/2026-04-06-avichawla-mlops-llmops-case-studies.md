---
title: "MLOps and LLMOps Case Studies"
source: "Daily Dose of Data Science"
date: 2026-04-06
topic: ai-engineering
tags: [mlops, llmops, kv-cache, case-study]
link: "https://blog.dailydoseofds.com/p/mlops-and-llmops-case-studies"
gmail_thread: "19d5f5153ee70245"
---

## Summary

This short issue announces the final chapter of Daily Dose of Data Science's 32-part MLOps and LLMOps courses: a set of case studies on how companies such as Booking.com, Uber, Stripe and DoorDash run ML and AI systems in production. It argues that production ML failures rarely come from model architecture and lists the operational causes that usually do, then outlines what the 18-part MLOps and 14-part LLMOps courses cover. The case-study chapter itself is paid.

## Key takeaways

- Model accuracy is not the business metric: Booking.com ran 150+ production models and found that better offline accuracy often did not improve business outcomes.
- Production ML usually breaks in the operational layers: silent distribution shift, stale embeddings in a feature store, label leakage the eval pipeline missed, or a KV cache sized for 512 tokens when real prompts routinely exceed 4,000.
- The MLOps toolkit spans reproducibility and data versioning, feature stores, CI/CD for models, containerised deployment on Kubernetes and EKS, and drift monitoring with Evidently, Prometheus and Grafana.
- LLMOps adds tokenisation and attention internals, context and prompt management, evaluation of open-ended and multi-turn output, fine-tuning (LoRA, QLoRA, RLHF, DPO, GRPO) and inference optimisation (KV caching, PagedAttention, FlashAttention, speculative decoding, continuous batching).

## Links

- [MLOps/LLMOps case studies (final chapter)](https://www.dailydoseofds.com/llmops-mlops-miscellaneous-part-1/) — The case-study chapter on how big-tech, fintech, banking and e-commerce companies built and operated ML and AI systems, including their failures and constraints. (not read: fetch limit)
- [MLOps crash course, Part 1](https://www.dailydoseofds.com/mlops-crash-course-part-1/) — Start of the 18-part course on running traditional ML in production, from versioning with W&B to deployment and monitoring. (not read: fetch limit)
- [LLMOps crash course, Part 1](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — Start of the 14-part course on operating foundation models, from tokenisation to serving topology. (not read: fetch limit)

## Packages and tools

- [Evidently](https://github.com/evidentlyai/evidently) — Open-source library for data and model drift monitoring and ML evaluation · area: observability
- [Prometheus](https://github.com/prometheus/prometheus) — Metrics collection and alerting, used here for model monitoring · area: observability
- [Grafana](https://github.com/grafana/grafana) — Dashboards over monitoring data · area: observability
- [Weights & Biases](https://github.com/wandb/wandb) — Experiment tracking and artifact versioning for reproducible ML · area: ai-llm

## Worth learning next

- Sizing KV cache and context limits from real production prompt lengths when self-hosting an LLM.
- Drift monitoring for an ML-backed API with Prometheus metrics and Grafana alerts.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/mlops-and-llmops-case-studies
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d5f5153ee70245)
