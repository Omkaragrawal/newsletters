---
title: "EP204: 11 Ways To Use AI To Increase Your Productivity"
source: "ByteByteGo"
date: 2026-02-28
topic: llm-usage
tags: [ai-tools, productivity, postgresql, mysql, networking, gpu]
link: "https://blog.bytebytego.com/p/ep204-11-ways-to-use-ai-to-increase"
gmail_thread: "19ca5198cae69319"
---

## Summary

The weekly ByteByteGo system design refresher with five visual explainers: a map of AI tools for everyday work (19 tools across 11 uses), a checklist of AI/ML interview topics split into traditional and modern AI, PostgreSQL versus MySQL architecture, why AI workloads need GPUs and TPUs, and the protocol stack behind loading a URL. The text is short and the details live in the diagrams.

## Key takeaways

- PostgreSQL runs one OS process per connection under a postmaster, with shared memory and separate background workers (writer, vacuum, WAL); MySQL runs one server process with a thread per connection and pluggable storage engines (InnoDB, MyISAM). Process-per-connection is why Postgres usually needs a pooler such as PgBouncer at high connection counts.
- AI is mostly huge matrix multiplications: CPUs do them sequentially with constant memory round-trips, GPUs spread them over hundreds of cores, and TPUs use a systolic array where each cell multiplies, adds to a running sum and passes values to its neighbour, cutting memory I/O further.
- Each network layer does one job: DNS resolves names, IP moves packets hop by hop with no guarantees, TCP adds handshake, ordering and retransmission, UDP skips all that (used by streaming, games and QUIC), TLS turns HTTP into HTTPS. That narrow scope per layer is why the internet scales, and it tells you which layer to suspect when something breaks.
- AI/ML interviews test fundamentals from both "traditional" ML and modern neural-network topics (transformers, RAG, post-training); be ready to explain how each works, when it fails and the trade-offs.
- Productivity examples: upload long technical posts to NotebookLM and query them, and turn meeting transcripts into action items with a tool like Otter.ai.

## Links

- [Otter.ai](https://otter.ai/) — Meeting transcription service the issue suggests for turning transcripts into action items, decisions and highlights. (not read: fetch limit)

## Packages and tools

- [NotebookLM](https://notebooklm.google.com/) — Google's notebook that answers questions and summarises over documents you upload. · area: ai-llm
- [Otter.ai](https://otter.ai/) — AI meeting transcription and summaries. · area: ai-llm
- [PostgreSQL](https://www.postgresql.org/) — Process-per-connection relational database. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Thread-per-connection relational database with pluggable storage engines (InnoDB, MyISAM). · area: databases-orms

## Worth learning next

- Connection pooling for Postgres from Node.js (pg Pool, PgBouncer transaction mode) and why it matters more than for MySQL.
- TCP versus QUIC/HTTP3 for APIs and how head-of-line blocking differs.
- Debugging by layer: a quick checklist (DNS, TCP connect, TLS, HTTP) for failing outbound calls.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep204-11-ways-to-use-ai-to-increase
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca5198cae69319)
