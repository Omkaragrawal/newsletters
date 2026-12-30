---
title: "12 AI System Design Patterns Behind Every LLM Product: From Retrieval to Guardrails"
source: "System Design Nuggets"
date: 2026-12-28
topic: ai-engineering
tags: [rag, hybrid-search, agent-memory, guardrails, system-design]
link: "https://designgurus.substack.com/p/12-ai-system-design-patterns-behind"
gmail_thread: "1a2bd85797ccdcae"
---

## Summary

A guide to the dozen patterns most LLM products are assembled from, each tied to the weakness of a plain model call that it fixes, what it costs, and when to leave it out. One travel assistant that answers booking questions and can change bookings is followed throughout. The email carries the first three patterns (RAG, hybrid search, conversation memory); the rest, through routing, caching and guardrails, are in the full post.

## Key takeaways

- Learn each LLM pattern by the weakness it fixes, because that also tells you when to leave it out; products that look unrelated (legal search, travel assistant) reuse the same retrieval, router, cache and check boxes.
- RAG fits fast-changing facts like refund policies: update the document and the next answer uses it, with no retraining. Ask the model to cite the passage used. The ceiling is the search: if the right passage is not retrieved, the model has nothing to work with.
- Hybrid search fixes semantic search's blind spot for exact codes and names ("fare KX7"): run keyword and vector search, then merge with reciprocal rank fusion, which uses only rank positions so the two score scales never need comparing. Skip it if users never type codes, names or product numbers.
- Conversation memory: instead of resending the whole chat, keep the last few turns verbatim, summarise older ones, and store key facts (booking number, dates) as separate fields, since summaries drop details. Keep the full history in the database so you can look things up again.

## Links

- Classic RAG vs GraphRAG vs Agentic RAG — The newsletter's earlier comparison of retrieval approaches, linked from the RAG pattern. (not read: from issue text; redirect-only link)

## Worth learning next

- Implement reciprocal rank fusion over PostgreSQL full-text search and pgvector results in a Node.js service.
- Design a memory store for a support bot: recent turns, rolling summary and structured facts, with an eval that checks no key fact is lost.

## Source

- Issue on the web: https://designgurus.substack.com/p/12-ai-system-design-patterns-behind
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bd85797ccdcae)
