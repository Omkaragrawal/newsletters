---
title: "DIY #25 - Graph RAG in Python: what's on the menu?"
source: "Machine Learning Pills"
date: 2026-12-03
topic: ai-engineering
tags: [rag, graph-rag, knowledge-graphs, retrieval, python]
link: "https://mlpills.substack.com/p/diy-25-graph-rag-in-python-whats"
gmail_thread: "1a23b85e647cf1f2"
---

## Summary

A hands-on comparison of passage retrieval and Graph RAG using a small menu/recipe/nutrient dataset. A three-hop question (which menu recipe uses an ingredient that provides fibre) defeats keyword search, which returns topically similar but useless passages, while following graph edges from the menu to recipe to ingredient to nutrient retrieves exactly the three supporting passages. The code builds facts with source IDs, an IDF keyword baseline, and an adjacency-list traversal using only the standard library.

## Key takeaways

- RAG = retrieve passages (keywords, embeddings or both), augment the prompt with them (with IDs for citation), generate. Updating the index needs no retraining.
- Passage search works when one passage holds the answer, but multi-hop answers spread across passages can fall below the top-k cutoff if they share few words with the question.
- Graph RAG stores entities as nodes and relationships as edges, with each edge carrying the ID of the passage that supports it, so a traversal path maps directly to evidence.
- Weak points: a missing edge stops the traversal and a bad entity match leads to the wrong node, so entity normalisation/aliases (garbanzo vs chickpea) matter.
- Common hybrid: use keyword/vector search to find the starting entity, then the graph to decide where to look next. Local search explores from a named entity; global search summarises clusters of nodes for broad questions.
- Stronger passage baselines include stemming, embeddings, rerankers or decomposing the question into sub-searches.

## Links

- [DIY #25 - Graph RAG in Python: what's on the menu?](https://mlpills.substack.com/p/diy-25-graph-rag-in-python-whats) — The article itself; it has no outbound references besides a card for the author's earlier GraphRAG issue, and the free part stops at the start of the graph-traversal step, with the notebook for paid subscribers.

## Packages and tools

- [Python collections](https://docs.python.org/3/library/collections.html) — Standard-library module whose defaultdict holds the adjacency list for the graph traversal · area: utilities
- [Python re](https://docs.python.org/3/library/re.html) — Standard-library regex module used to tokenise passages for the keyword baseline · area: utilities
- [Python math](https://docs.python.org/3/library/math.html) — Standard-library module whose log function computes IDF weights · area: utilities
- [Jupyter](https://jupyter.org/) — Notebook format of the companion code offered to paid subscribers · area: utilities

## Worth learning next

- Building the same multi-hop retrieval with Postgres (recursive CTEs) or a graph store alongside pgvector.
- Entity extraction and resolution with an LLM to populate a knowledge graph from documents.

## Source

- Issue on the web: https://mlpills.substack.com/p/diy-25-graph-rag-in-python-whats
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23b85e647cf1f2)
