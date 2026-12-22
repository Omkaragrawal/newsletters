---
title: "GraphRAG: Combining Knowledge Graphs with Vector Search"
source: "System Design Roadmap"
date: 2026-12-18
topic: ai-engineering
tags: [graphrag, knowledge-graphs, vector-search, hybrid-search, rag]
link: "https://systemdr.systemdrd.com/p/graphrag-combining-knowledge-graphs"
gmail_thread: "1a28734c17f4ceab"
---

## Summary

Vector search finds text that looks like the question, but multi-hop questions need facts whose text looks nothing like it (a team directory page that never mentions the failing service). GraphRAG adds a knowledge graph of extracted entities and relations to the same corpus and merges graph and vector results before generation. The free part covers indexing, the hybrid query path and the main tuning knobs. Paid post: only the free preview is covered.

## Key takeaways

- Seed the graph walk from the top vector hits as well as from entities named in the question; otherwise questions that name nothing ("which database stores data for the service that sends refund emails?") return nothing from the graph.
- Indexing does three things: chunk and embed as usual, extract entities and resolve them to canonical nodes ("checkout api" and "checkout-api" become one), and store relations as edges that keep the ids of the chunks they came from.
- An edge without provenance can steer retrieval but can't be cited, so the model ends up asserting relationships it has no text for.
- Query path: embed and fetch nearest chunks, link entities, walk one or two hops halving the score per hop, then rank candidate chunks by a weighted mix of cosine similarity and graph proximity and take the top k.
- One hop rarely reaches far enough, three hops reaches most of a small company; tune hop depth and the fusion weight on labelled questions, never by eye.

## Links

- [GraphRAG: Combining Knowledge Graphs with Vector Search](https://systemdr.systemdrd.com/p/graphrag-combining-knowledge-graphs) — The post itself; the free preview has no outbound content links.

## Worth learning next

- Build a small GraphRAG over service runbooks and an ownership directory: entities in Postgres or Neo4j, embeddings in pgvector, a Node.js retriever that fuses both.
- Retrieval evals with a labelled question set to tune hop depth and fusion weight.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/graphrag-combining-knowledge-graphs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28734c17f4ceab)
