---
title: "Build a Jev-powered Agentic RAG"
source: "Daily Dose of Data Science"
date: 2026-10-23
topic: ai-engineering
tags: [agentic-rag, reranking, multimodal, human-in-the-loop, pgvector]
link: "https://blog.dailydoseofds.com/p/build-a-jev-powered-agentic-rag"
---

## Summary

The issue walks through a support-desk RAG system that checks whether retrieved evidence is enough before it answers, and opens a ticket for a human when it is not. Text chunks and rendered page images are embedded into the same vector space with a multimodal embedding model, so a text question can retrieve a page whose answer sits in a diagram or screenshot. An open-weight decision model (d1-3B, in the same family of ideas as Jev) reranks candidates and scores answerability; only candidates that clear a threshold reach the generation model. Rep replies to escalated tickets are saved back into the knowledge base. The backend runs on a sponsor's Postgres-plus-pgvector platform, but the gate-then-generate-or-escalate pattern is the main lesson.

## Key takeaways

- Decision models return structured judgments (a choice, a score on a scale, or a yes/no probability) instead of free text, which suits relevance and answerability checks.
- Pipeline: embed question and any screenshot, search text chunks and page images separately, merge per page, rerank, then apply the answerability gate.
- If nothing passes, retry once with a wider search; if it still fails, open a ticket instead of calling the LLM, and log every decision.
- Keep text and image thresholds in a database table so they can be tuned without code changes.
- Index whole page images rather than extracted figures, because vector diagrams lose captions and context when pulled out.
- On 75 labelled questions, the decision gate had the best accuracy and was the only pipeline that held up on image-only questions; a BGE text reranker avoided wrong answers but escalated most image questions.

## Worth learning next

- Answerability or "insufficient evidence" gates as a guard against hallucinated RAG answers
- Multimodal embeddings and page-image indexing in pgvector
- Designing the human-review loop (ticket queue, real-time updates, feedback into retrieval) in a Node.js backend
