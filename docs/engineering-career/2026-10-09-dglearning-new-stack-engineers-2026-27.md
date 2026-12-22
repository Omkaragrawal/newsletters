---
title: "The New Stack: What Engineers Are Expected to Know in 2026-27"
source: "Cracking the Tech Interview"
date: 2026-10-09
topic: engineering-career
tags: [career-growth, interview-prep, skills-roadmap, ai-engineering]
link: "https://dglearning.substack.com/p/the-new-stack-what-engineers-are"
gmail_thread: "1a11e4fff039568f"
---

## Summary

A map of what interviewers now treat as baseline for software engineers: sharp fundamentals plus working knowledge of LLM APIs and RAG, AI-aware observability, event-driven and streaming design, and the platform layer (Kubernetes, IaC, GitOps, shift-left security). It shows how system design questions got wider, not harder, and ends with a reading list.

## Key takeaways

- Fundamentals are the floor: distributed systems (consistency, replication lag, failure modes) and DSA are back; seniors should be able to design a rate limiter or notification system from scratch.
- AI literacy is baseline: prompt construction, token budgets, stream vs batch, RAG (chunking, embeddings, pgvector/Pinecone/Weaviate, retrieval evals), treating the context window as a scarce resource, and writing programmatic evals.
- Observability now adds per-request-type token usage and model latency, prompt drift after model updates, and hallucination/quality metrics, on top of OpenTelemetry traces.
- Real-time is the default: Kafka/Flink, backpressure, consumer lag and exactly-once semantics, plus SSE/WebSockets for streaming AI responses.
- Platform layer: write a Kubernetes manifest, set resource limits, debug a failing pod, use Terraform or Pulumi, extend CI/CD, catch vulnerabilities before review.
- Example widening: "design Twitter's feed" (2023) becomes "personalised course recommendations with an LLM for 10M users", adding behaviour pipelines, vector search, LLM latency, personalised caching and token cost modelling.
- Reading list: Designing Data-Intensive Applications; Anthropic docs, OpenAI cookbook, Hugging Face NLP course; OpenTelemetry docs; DORA reports.

## Links

- [The New Stack: What Engineers Are Expected to Know in 2026-27](https://dglearning.substack.com/p/the-new-stack-what-engineers-are) — The post itself; the reading list names resources without links.

## Packages and tools

- [OpenTelemetry](https://opentelemetry.io/) — Standard tracing/metrics instrumentation the post calls table stakes. · area: observability
- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector extension named among RAG stores. · area: databases-orms
- [Apache Flink](https://flink.apache.org/) — Stream processor named alongside Kafka for real-time design. · area: messaging-queues
- [Terraform](https://www.terraform.io/) — Infrastructure-as-code tool expected at a working level. · area: devops-infra

## Worth learning next

- Kafka consumer lag, backpressure and exactly-once in a Node.js consumer (KafkaJS).
- Adding token and latency metrics per LLM call to OpenTelemetry traces.

## Source

- Issue on the web: https://dglearning.substack.com/p/the-new-stack-what-engineers-are
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11e4fff039568f)
