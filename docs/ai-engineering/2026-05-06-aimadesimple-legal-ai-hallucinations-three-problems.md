---
title: "Why Legal AI Hallucinations Are Three Different Problems, And Most Tools Only Catch One"
source: "Artificial Intelligence Made Simple"
date: 2026-05-06
topic: ai-engineering
tags: [rag, knowledge-graphs, hallucinations, legal-ai, ai-product]
link: "https://www.artificialintelligencemadesimple.com/p/why-legal-ai-hallucinations-are-three"
gmail_thread: "19dfb1e4b199809d"
---

## Summary

A companion guide to a livestream in which Devansh (founder of the legal AI product Irys by Iqidis) talks with Ryan Estes about legal AI. He splits "hallucination" into three failure types and argues that chunk-and-embed RAG can only catch the easiest one, so serious legal work needs a knowledge graph that tracks entities, jurisdictions and contradictions across documents. The second half is founder strategy: architectural assumptions as a moat, open source as a way to buy access to labs, a newsletter as peer recruitment rather than lead generation, and being honest about whether you are building a business or a mission.

## Key takeaways

- Three kinds of hallucination: (1) an invented source, (2) a real source used out of scope (wrong jurisdiction, overturned, not applicable), (3) a locally correct claim contradicted by something elsewhere in the corpus. Type 1 is cheap to catch with an existence check; types 2 and 3 cause the real damage.
- Cosine similarity has no notion of contradiction, validity or jurisdiction: two opposite rulings can sit next to each other in vector space, and "doc 47 invalidates doc 12" is a relation vector search cannot represent.
- The proposed fix is a continuously updated knowledge graph with entity, proposition and contradiction edges that the system walks at query time, instead of bigger context windows or better embeddings.
- Products carry baked-in assumptions (autocomplete assistant vs autonomous agent) in every API, state machine and UX choice, which is why Copilot could not become Cursor and Cursor could not become Claude Code; this is a moat competitors can't see from outside.
- When your audience is not your buyer, measure the audience by the information and talent it brings, not by conversions.

## Links

- [Iqidis (Irys)](https://iqidis.ai) — The legal AI platform discussed, free to sign up, built on graph-based context across a case's documents (not read: fetch limit).
- [How we built an efficient Knowledge Intensive RAG for Legal AI at IQIDIS](https://artificialintelligencemadesimple.substack.com/p/how-we-built-an-efficient-knowledge) — Earlier post from the same newsletter on the retrieval design behind the product; found by search as background, not linked in this issue (not read: fetch limit).

## Packages and tools

- [Irys by Iqidis](https://iqidis.ai) — Legal AI workspace that builds a cross-document knowledge graph instead of chunked vector retrieval · area: ai-llm

## Worth learning next

- GraphRAG and knowledge-graph retrieval: how entity and relation extraction changes what questions a RAG system can answer.
- Contradiction detection and citation validation as an eval layer for any RAG pipeline you build.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/why-legal-ai-hallucinations-are-three
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dfb1e4b199809d)
