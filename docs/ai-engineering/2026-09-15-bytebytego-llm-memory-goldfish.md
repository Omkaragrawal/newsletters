---
title: "Do LLMs Have the Memory of a Goldfish?"
source: "ByteByteGo"
date: 2026-09-15
topic: ai-engineering
tags: [agent-memory, context-window, context-engineering, prompt-caching, embeddings]
link: "https://blog.bytebytego.com/p/do-llms-have-the-memory-of-a-goldfish"
gmail_thread: "1a0a5b7538944d5b"
---

## Summary

LLMs have no persistent memory of a user: each API call sees only its trained weights plus whatever the application places in the context window. The article separates trained memory, working memory (the context window) and persistent application memory, explains why long chats get expensive and degrade, and walks through the techniques apps combine to fake continuity: sliding windows, summaries and compaction, structured fact extraction, vector-store retrieval, long-term profiles and cross-session memory.

## Key takeaways

- Messages APIs are stateless: the app must resend history (or use server-managed conversation state, which still is not model memory); every response comes from weights plus supplied context.
- Treat the context window as a budget shared by system prompt, tool definitions, history, retrieved documents and the answer; large windows still suffer "context rot", so selecting context matters.
- Resending history makes cost grow quadratically: ten rounds of about 1,000 tokens each process about 55K input tokens; prompt caching cuts cost and latency of repeated prefixes but is an optimisation, not memory.
- Summaries are lossy and repeated summarising drifts like photocopying; store exact facts (preferences, IDs, confirmed decisions, deadlines) as structured fields instead.
- Vector-backed memory picks which past passages deserve context space; attach metadata (user, project, date, memory type) to avoid retrieving similar-but-wrong or stale decisions.
- Long-term profiles should hold only durable, repeatedly confirmed preferences, with timestamps and sources so they can be updated.

## Links

- [Do LLMs Have the Memory of a Goldfish?](https://blog.bytebytego.com/p/do-llms-have-the-memory-of-a-goldfish) — The full article with token-budget examples, an entity-extraction JSON sample and the cross-session memory flow. (not read: from issue text)

## Worth learning next

- Implementing conversation compaction and a structured memory table in Postgres for a Node.js chat service
- Prompt caching rules (stable prefixes) for Anthropic and OpenAI APIs
- Metadata filtering in vector search (pgvector) for per-user memory

## Source

- Issue on the web: https://blog.bytebytego.com/p/do-llms-have-the-memory-of-a-goldfish
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a5b7538944d5b)
