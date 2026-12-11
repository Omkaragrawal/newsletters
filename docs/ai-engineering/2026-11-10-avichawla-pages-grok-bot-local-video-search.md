---
title: "Pages in Grok Bot, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-10
topic: ai-engineering
tags: [embeddings, multimodal, ai-agents, quantization]
link: "https://blog.dailydoseofds.com/p/pages-in-grok-bot-clearly-explained"
---

## Summary
This issue has three parts. A sponsored item describes MongoDB Atlas ephemeral clusters, which let a coding agent create a live database with one API call while only a human can claim it. The main item is a video walkthrough of Grok Bot Pages, persistent interactive dashboards that a bot can create and keep updating at one address. The last item builds a fully local "chat with video" search using the multimodal EmbeddingGemma 2 model, with concrete indexing and search numbers.

## Key takeaways
- Agent setup often stalls on steps designed for humans (accounts, connection strings); agent-friendly provisioning with human claim-and-own is an emerging pattern.
- Unclaimed ephemeral databases pause after 2 days and delete after 7, so abandoned experiments clean themselves up.
- Publishing agent output to a persistent page, rather than chat messages, makes work easier to revisit and share.
- A multimodal embedding model puts text, images, video and audio in one vector space, so a text query can retrieve video frames.
- Indexing a 60-second video locally took about 29 seconds on CPU, while each search took about 25 ms: pay once for indexing, then search cheaply.
- Model quantization shrinks weights, but the vector index is a separate cost; binary quantization cuts raw vector storage by 32x.

## Worth learning next
- Build a small semantic search over your own docs with an embedding model and a vector store, then try binary quantization to cut storage.
- Think about how your own services could support agent-friendly provisioning with an explicit human approval step.
