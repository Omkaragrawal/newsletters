---
title: "AI System Design Interview Insider 2027: Big Tech & AI Labs Preparation Guide"
source: "AI Engineering Insider"
date: 2026-11-07
topic: ai-engineering
tags: [system-design-interview, interview-prep, rag, inference-serving, capacity-estimation]
link: "https://aiengineeringinsider.substack.com/p/ai-system-design-interview-insider"
---

## Summary

A preview of a paid guide: 55 of 110 AI/ML system design questions collected from interview loops at 18 companies, grouped by company with a note on each company's interview style. The questions show what AI system design rounds now look like: RAG pipelines with ACLs, agent harnesses and evals, model routing, inference batching, GPU scheduling and weight distribution. It ends with five back-of-envelope numbers to have ready. The worked answers are behind the paywall.

## Key takeaways

- Common themes: LLM chatbots and RAG end to end (Amazon, Microsoft, OpenAI multi-tenant RAG with hybrid retrieval, reranking and ACLs), agents (ticket investigation, code review, computer use), and model routing between fast and cheap models (Google).
- Infra-heavy questions at AI labs: inference batching systems, routing/batching on an 8-GPU pool, a 100K requests/second token-generation service, peer-to-peer model weight distribution and safe weight activation (Anthropic); GPU credit management and fine-tuning platforms (OpenAI).
- Classic systems questions still appear with an AI framing: ad frequency capping (Netflix), ML job scheduler for mixed CPU/GPU clusters, feed ranking (LinkedIn).
- Style notes: Google leans to storage/data choices, Meta to product prompts with scale handled early, Amazon mixes Leadership Principles into the technical round, OpenAI pushes to 10x/100x/1000x.
- Numbers: average QPS = daily requests / 86,400, plan peak at 2-3x; KV cache per token = 2 x layers x KV heads x head dim x bytes (~330 KB/token for a 70B GQA model in BF16); Adam mixed-precision training needs ~16 bytes per parameter before activations; decoding is memory-bound so batching buys throughput; budget ~$3 per H100-hour.

## Worth learning next

- Practising one end-to-end answer: multi-tenant RAG with ACL-aware retrieval on Postgres/pgvector behind a Node.js API.
- Designing an inference batching and routing layer with a queue (Kafka or SQS) in front of GPU workers.
