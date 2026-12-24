---
title: "EP220: RAG vs Graph RAG vs Agentic RAG"
source: "ByteByteGo"
date: 2026-06-27
topic: ai-engineering
tags: [rag, graph-rag, agentic-rag, redis, api-security, testing]
link: "https://blog.bytebytego.com/p/ep220-rag-vs-graph-rag-vs-agentic"
gmail_thread: "19f09b81474e94ec"
---

## Summary

ByteByteGo's weekly system design refresher compares three ways to connect an LLM to your data (standard RAG, Graph RAG with local and global search, and agentic RAG with a planner and a checker agent) and says when each is worth its cost. The other sections list the ten data structures built into Redis 8, twelve API security basics, a design patterns cheat sheet, and the testing pyramid. The only outbound link is a sponsor slot, so this note has no Links section.

## Key takeaways

- Pick the RAG style by the question, not the hype: standard RAG (embed, top-K chunks, answer) is fast and cheap but nothing catches a wrong chunk; Graph RAG suits structured domains like legal, compliance or biomedical but is costly to build and slow to update; agentic RAG handles multi-step questions with self-correction but is slower, pricier and harder to debug.
- Graph RAG routes the query first: specific questions go to local search (vector match on entities, then graph traversal for linked context), broad ones to global search (batches of community reports scored for relevance by the LLM, no vector search at all).
- In agentic RAG, one agent splits the query into sub-questions and picks sources, and a second agent checks whether the retrieved context answers the question, re-retrieving if not.
- Redis 8 ships ten built-in structures: strings, hashes, lists, sets, sorted sets, streams (append-only log with consumer groups and pending-message tracking), JSON with JSONPath updates, geospatial (a sorted set with geohash scores), vector sets for ANN search, and time series with retention and downsampling.
- API security basics: OAuth/OIDC with PKCE and short-lived tokens, object/function/field-level authorization on every request (BOLA is still the top API flaw), minimal scopes and response fields, TLS outside and mTLS inside, vault-held rotated keys, schema validation at the gateway, per-user quotas and timeouts, idempotency keys and anti-bot on login/checkout/OTP, outbound allowlists that block metadata endpoints, deny-by-default CORS and generic errors, an inventory of every endpoint and shadow API, and auth events to a SIEM with alerts on 401 spikes.
- The testing pyramid: many fast, cheap unit tests at the base, fewer integration tests for APIs, databases and external services, and a small number of slow, costly end-to-end tests at the top.

## Packages and tools

- [Redis](https://github.com/redis/redis) — In-memory data store; Redis 8 includes JSON, vector sets and time series as built-in types. · area: databases-orms

## Worth learning next

- Redis Streams with consumer groups as a lightweight alternative to Kafka for small Node.js job pipelines, and where it stops being enough.
- An API security checklist for an Express/Fastify service: BOLA checks, schema validation, rate limits and SSRF egress controls.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep220-rag-vs-graph-rag-vs-agentic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f09b81474e94ec)
