---
title: "Google AI, ML, RAG and Agentic-AI Interview Questions (2026)"
source: "AI Engineering Insider"
date: 2026-10-27
topic: ai-engineering
tags: [interview-prep, rag, agents, llm-inference, evals]
link: "https://aiengineeringinsider.substack.com/p/google-ai-ml-rag-and-agentic-ai-interview"
gmail_thread: "1a17bd9517606945"
---

## Summary

A list of about 138 questions and 27 coding problems associated with Google's AI/ML engineering loop, each tagged by evidence strength: reported by candidates, vendor-tagged, prep-only synthesis, or untraced practice. The honest headline is that classic ML system-design prompts (content moderation, autocomplete, YouTube recommendations) are well reported, while most RAG, agent and LLM-serving prompts floating around are practice scenarios rather than confirmed transcripts. Coding and a resume-driven ML deep dive weigh as much as system design. The email carries only the questions; model answers are in a paid guide.

## Key takeaways

- Treat exact wording as approximate; use the topic clusters as the signal. Reported ML design prompts: content-policy violation detection, mobile autocomplete/spell-check, email smart reply, YouTube and job recommendations, type-ahead.
- Typical follow-ups: optimise inference throughput, choice of loss, what data to collect, avoiding feedback loops and bias, recovering from a corrupt model or a bad training batch.
- RAG prompts focus on chunking/embeddings/vector store choice, sub-50 ms retrieval over millions of PDFs, separating retrieval precision/recall from generation quality, hybrid dense+sparse retrieval, and per-user access control over confidential docs.
- Agent prompts: tool definitions and failure recovery, non-deterministic loops, trajectory and tool-selection evals, context-cache invalidation over changing documents, diagnosing a task-success drop after a model checkpoint update.
- Serving prompts: distributed LLM serving with PagedAttention, KV-cache compression and continuous batching; an ads LLM at 100k QPS with p99 under 100 ms; routing between small and frontier models under a cost budget.
- Coding problems lean practical: thread-safe conversation buffer with token truncation, cycle detection in tool dependencies (topological sort), streaming JSON-schema enforcement, multi-tenant rate limiter, LRU variants, async retries with backoff.
- Useful practice drill: estimate GPU memory for a 70B model at FP16 vs INT8 serving 32 concurrent 8K-token requests, separating weights from KV cache.

## Links

- [Google AI, ML, RAG and Agentic-AI Interview Questions (2026)](https://aiengineeringinsider.substack.com/p/google-ai-ml-rag-and-agentic-ai-interview) — The post itself has no outbound content links beyond its paid guide; it lists about 138 questions and 27 coding problems tagged by how strong the evidence is that Google actually asks them.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io) — Agent tool protocol; a practice drill asks when to use it versus A2A. · area: ai-llm
- [A2A protocol](https://github.com/a2aproject/A2A) — Agent-to-agent communication protocol, the other half of that drill. · area: ai-llm
- [BigQuery](https://cloud.google.com/bigquery) — Google's serverless data warehouse; one prompt asks for an agent that turns natural language into BigQuery pipelines. · area: databases-orms

## Worth learning next

- Work the backend-flavoured coding problems in Node.js/TypeScript: token-bounded conversation buffer, tool-dependency topological sort, multi-tenant rate limiter.
- KV-cache sizing arithmetic for LLM serving capacity planning.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/google-ai-ml-rag-and-agentic-ai-interview
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17bd9517606945)
