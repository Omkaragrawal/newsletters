---
title: "RAG vs. Vectorless RAG, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-10-31
topic: ai-engineering
tags: [rag, vector-search, retrieval, speculative-decoding, inference]
link: "https://blog.dailydoseofds.com/p/rag-vs-vectorless-rag-clearly-explained"
---

## Summary

The main piece explains where similarity-based RAG fails on long, structured documents and how "vectorless" RAG replaces embeddings with LLM reasoning over a table-of-contents tree. It compares accuracy and cost on a benchmark from the PageIndex team and says when each approach fits. A shorter piece explains speculative decoding with the DFlash + Weaver drafter. Running a 9B model on a MacBook, it reached about 4x plain decoding and 2.6x regular speculative decoding.

## Key takeaways

- The chunk closest to the question is often not the one that answers it. Annual reports from different years share a template, so an FY2022 question can retrieve an FY2025 chunk. Cross-references like "see Appendix G" retrieve the pointer but not the table it points to.
- Contextual retrieval plus a reranker helps (Anthropic reports top-20 failures dropping from 5.7% to 1.9%), but it still ranks text by how similar it looks.
- Vectorless RAG parses each document's layout into a tree of sections (title, page range, short summary), with no chunking. At query time the LLM reads the tree, picks sections, pulls them in full, and goes back for more if the evidence is not enough. It answers with page citations and uses chat history for follow-ups.
- In the PageIndex team's own benchmark (63 questions over five annual reports), tree retrieval got all 63 right at about $110 per 1,000 queries. Vector search got 92.1% only at top-100 (about $134), and at most 76.2% at top-10 (about $15).
- Costs: every hop is an LLM call, so latency is higher. Building a tree can take 2–5 minutes of LLM calls per document. It only helps when documents have real structure. Use trees for filings, contracts and manuals, and vectors for lots of short, unrelated text.
- Speculative decoding: a cheap drafter proposes tokens and the main model checks them in one pass. Weaver, a single 56.7M-parameter layer, picks drafts left to right and builds a tree of continuations, giving about 7.5 tokens per pass of the main model.

## Worth learning next

- Building a hybrid retriever in a Node.js RAG service: a vector search first pass, then LLM-guided navigation of document structure for long PDFs.
- RAG evaluation: measuring retrieval accuracy, cost per 1,000 queries and latency on your own question set before choosing an approach.
- How speculative decoding is configured in serving engines such as vLLM, and when draft-model speedups survive batching.
