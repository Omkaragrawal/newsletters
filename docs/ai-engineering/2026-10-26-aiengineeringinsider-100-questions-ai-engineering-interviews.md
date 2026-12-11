---
title: "The 100 Questions That Haunt AI Engineering Interviews 2026"
source: "AI Engineering Insider"
date: 2026-10-26
topic: ai-engineering
tags: [interview-prep, rag, agents, evals, llm-inference, guardrails]
link: "https://aiengineeringinsider.substack.com/p/the-100-questions-that-haunt-ai-engineering"
---

## Summary

An announcement of a 179-page paid guide of 100 scenario-based AI engineering interview questions. The free email lists all 100 questions in eight parts: fundamentals and prompting, RAG architecture, RAG evaluation and grounding, agents, fine-tuning, inference and scaling, system design and reliability, and security, governance and cost. The model answers and follow-ups are behind the paywall, but the question list itself works as a study checklist of production failure scenarios. It also names the two habits it says sit behind every strong answer.

## Key takeaways

- Interviews now hand you a broken production system (a looping agent, rising LLM bills, a wrong citation) and watch how you reason, instead of asking for definitions.
- The first diagnostic question for any wrong answer: did the right evidence ever reach the model? If not, it is a retrieval problem; if it did, it is a generation problem, and fixing the other side will not help.
- Promise measurable contracts, not vague reassurance: for "temperature 0 still gives different answers", promise stable decisions and explain how you will measure them rather than identical wording.
- A suggested answer structure for any round: clarify, frame, explain, measure, stress-test, close.
- Recurring themes in the questions: prompt versioning and CI regression gates, hybrid search and reranking within a latency budget, ACL-aware retrieval and multi-tenant isolation, and abstention ("I don't know").
- Agent questions focus on runaway tool loops, permission and approval models for actions such as refunds, indirect prompt injection, idempotent tool calls and tool discovery across hundreds of MCP tools.
- Inference and operations questions cover KV-cache pressure at long context, 4-bit quantization checks, speculative decoding, autoscaling with slow model warm-up, provider 429s and outages, SLOs that include quality, and explaining a tripled LLM bill.

## Worth learning next

- Pick a few questions that match your stack (for example Q53 runaway tool loops, Q62 tool-call reliability, Q84 provider resilience) and practise answering them in the six-step structure.
- Retry, idempotency and circuit-breaker patterns for LLM and tool calls from a Node.js service.
- Retrieval evaluation metrics (recall@k, nDCG) and how to build a small labelled evaluation set.
