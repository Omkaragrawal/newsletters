---
title: "How to Get a RAG Engineer Offer at Google, OpenAI or Anthropic in 90 Days: 50 Real Interview Questions"
source: "AI Engineering Insider"
date: 2026-12-17
topic: ai-engineering
tags: [rag, graphrag, interview-prep, evals, access-control, hybrid-search]
link: "https://aiengineeringinsider.substack.com/p/how-to-get-a-rag-engineer-offer-at"
gmail_thread: "1a280b3a8189146f"
---

## Summary

A promotion for the author's RAG and GraphRAG system design book that carries real substance: a 12-week study plan where each week ends with a measurable proof, the architecture of the companion open-source lab (a layered Python package with six provider-agnostic protocols and three hard safety gates on the query path), and 50 RAG interview questions reported from 14 AI companies, each with a hint.

## Key takeaways

- Enforce RAG safety in code, not in the prompt: abstain without calling the model when no hit clears a score floor; validate that every answer sentence cites a valid source block (regenerate once, then abstain); and build retrieval filters from the verified token, never the request body.
- Candidates fail RAG rounds for lack of numbers: know your retriever's recall@10, where the latency goes and why the system abstains. Gate CI on retrieval metrics (for example `--min-recall 0.8 --min-mrr 0.6` on a golden set).
- Give every chunk a stable ID, tenant, ACL groups, heading path, source and content hash, so unchanged content re-ingests cheaply and deletes are exact.
- Never retrieve globally and tell the generator to respect permissions: the model isn't a security boundary, so filter before the prompt; and treat a permission revocation as an event that must reach indexes, caches and already-generated reports.
- You can't mix old and new embedding models in one index (different vector spaces); version the index and switch over without downtime.
- BM25 wins on exact terms, dense retrieval on meaning; enterprise queries need both, merged with reciprocal rank fusion, then a reranker on a small candidate set.
- Put prompt parts in order from most stable to most variable so prompt caches (prefix matches) hit.

## Links

- [How to Get a RAG Engineer Offer ... in 90 Days](https://aiengineeringinsider.substack.com/p/how-to-get-a-rag-engineer-offer-at) — The post itself: book outline in eight phases, 12-week roadmap, lab architecture and the 50 questions with hints, grouped by company.
- [rag-graphrag-lab](https://github.com/aiengineeringinsider/rag-graphrag-lab) — The companion `raglab` Python package covering ingestion to GraphRAG, runnable offline with a fake model and hash embeddings, with an eval command for recall and MRR. (not read: from issue text)

## Packages and tools

- [rag-graphrag-lab (raglab)](https://github.com/aiengineeringinsider/rag-graphrag-lab) — Layered Python RAG/GraphRAG reference package with ChatModel, Embedder, VectorStore, Retriever, CrossScorer and PromptFn protocols. · area: ai-llm
- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector extension, one of the lab's vector stores. · area: databases-orms
- [sentence-transformers](https://www.sbert.net/) — Embedding and cross-encoder models used as providers in the lab. · area: ai-llm
- [LangGraph](https://www.langchain.com/langgraph) — Used for the bounded agentic RAG agent in the lab. · area: ai-llm

## Worth learning next

- Add the three code-enforced gates (score-floor abstain, citation validator, token-derived filters) to a Node.js RAG endpoint.
- Hybrid retrieval with BM25 plus vectors merged by RRF, measured with recall@k and MRR on a golden set in CI.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/how-to-get-a-rag-engineer-offer-at
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a280b3a8189146f)
