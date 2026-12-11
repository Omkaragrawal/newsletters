---
title: "AI Engineering Interviews in Europe: 20 Markets, 150 Questions"
source: "AI Engineering Insider"
date: 2026-11-03
topic: ai-engineering
tags: [interview-prep, llm-evals, rag, system-design-interview, data-privacy]
link: "https://aiengineeringinsider.substack.com/p/ai-engineering-interviews-in-europe"
---

## Summary

A survey of AI/ML engineering interview loops across 20 European markets, built from candidate reports and job postings from 2024-2026, with 150 tagged questions grouped by country and company. It finds a shared technical core (attention, LoRA and preference tuning, RAG evaluation, agents with tools, inference cost) plus a regulatory layer unique to Europe, where the EU AI Act and GDPR now shape system-design answers. The full model answers are in a paid guide; the email carries the questions and loop descriptions.

## Key takeaways

- Most European AI roles are applied LLM work (agents, MCP, RAG, evaluation), not pre-training; evaluation is becoming a job in itself (e.g. Evaluation-as-a-Service with LLM judges).
- Loop formats vary more than topics: logic/probability tests before HR, cloud-deployed take-homes, interrupted 30-minute ML designs, paper presentations, GPU take-homes, "ML bug squash" rounds.
- Representative technical questions: KV-cache memory per token and how GQA/sliding windows change it; memory budget for a 7B full fine-tune on 8x80 GB GPUs; PPO vs GRPO; evaluating RAG; designing an LLM gateway or an internal MCP server for secure data access; load-balancing an LLM service with mixed request types; circuit breakers around LLM providers.
- Backend/infra questions also appear: Kafka scaled but throughput didn't improve, Kubernetes DaemonSet vs StatefulSet, pod memory limits and probes for model servers, ingesting late/duplicated/out-of-order time series, a DB for millions of inserts per second.
- Europe-specific core questions: AI Act Article 50 transparency (from Aug 2026) and Annex III high-risk obligations (Dec 2027), GDPR erasure across RAG indexes/logs/fine-tuned models, EU-only or on-prem deployment, PII redaction in prompts, structured output (constrained decoding vs JSON mode vs validate-and-retry), and LLM-judge bias.

## Worth learning next

- Prepare answers for LLM-gateway and agent-platform design questions using a Node.js backend with rate limiting, fallbacks and circuit breakers.
- GDPR right-to-erasure design for RAG systems (index deletion, log retention, re-embedding).
