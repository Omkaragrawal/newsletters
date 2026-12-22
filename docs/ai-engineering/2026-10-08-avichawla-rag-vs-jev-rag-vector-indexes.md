---
title: "RAG vs. Jev + RAG, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-10-08
topic: ai-engineering
tags: [rag, reranking, vector-search, hnsw]
link: "https://blog.dailydoseofds.com/p/rag-vs-jev-rag-clearly-explained"
gmail_thread: "1a118e1be1e3030b"
---

## Summary

Three items: a sponsored intro to Speechmatics Linden speech-to-text for voice agents; an explainer on putting TypeSafe's Jev decision model between retrieval and generation to drop unhelpful passages and short-circuit unanswerable queries; and a summary of five vector index types (Flat, IVF, HNSW, IVF-PQ, ScaNN) and what each trades.

## Key takeaways

- Ranking and answerability are different questions: a reranker can put the "most relevant" passage first even when it doesn't actually support an answer, and the LLM then answers anyway.
- Jev + RAG keeps retrieval unchanged, scores each candidate against a typed question ("does this passage help answer the query?"), drops candidates below a threshold, and can also judge whether the remaining evidence is sufficient so the app returns "not in the documents" without calling the LLM.
- The gate can't recover a passage retrieval never returned; retrieval still sets the ceiling.
- Flat is exact but linear in collection size; IVF searches only the nearest clusters, with a probe count trading recall for latency.
- HNSW gives low latency and high recall at the cost of extra memory for its multilayer graph; IVF-PQ and ScaNN compress vectors to cut memory and compute for very large collections with some recall loss.

## Links

- RAG vs. Jev + RAG, clearly explained — the main explainer on the post itself (redirect only in the email).
- 5 vector DB indexing strategies — full article covering Flat, IVF, HNSW and IVF-PQ in depth (redirect only in the email). (not read: from issue text)
- Agent Engineering course parts 3 and 4 (routing, guardrails and approvals with LangGraph and Jev; planning, verification and stopping) and the 15-part RAG Systems course — the newsletter's own course material, linked only by redirect. (not read: from issue text)

## Packages and tools

- [Jev (TypeSafe)](https://typesafe.ai/) — Decision model that returns a probability per candidate for a typed question; used here as a reranker and answerability gate. · area: ai-llm
- [Speechmatics](https://www.speechmatics.com/) — Speech-to-text API; its Linden model targets voice agents (accents, noise, names, alphanumerics, ~250 ms final transcripts, 55+ languages). · area: ai-llm
- [ScaNN](https://github.com/google-research/google-research/tree/master/scann) — Google's vector search library using partitioning and quantization with re-scoring of top candidates. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent orchestration framework used in the course parts referenced. · area: ai-llm

## Worth learning next

- Adding a relevance/answerability gate to a RAG endpoint and measuring hallucination rate before and after.
- HNSW parameters (M, efConstruction, efSearch) in pgvector or OpenSearch.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/rag-vs-jev-rag-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a118e1be1e3030b)
