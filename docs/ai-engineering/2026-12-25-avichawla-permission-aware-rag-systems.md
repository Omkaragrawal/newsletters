---
title: "How to Build Permission-Aware RAG Systems"
source: "Daily Dose of Data Science"
date: 2026-12-25
topic: ai-engineering
tags: [rag, access-control, authorization, vector-search, multi-tenancy]
link: "https://blog.dailydoseofds.com/p/how-to-build-permission-aware-rag"
gmail_thread: "1a2aa6c6de227f6c"
---

## Summary

Explains why RAG over company documents leaks data by default: ingestion copies chunks into a vector database and throws away the source's access policy, so a user can retrieve text from a document they could never open. It walks through four techniques (filter after retrieval, filter during retrieval with per-chunk ACLs, keep permissions in sync, and combine pre- and post-filtering), then covers the leaks that remain elsewhere in the pipeline (semantic cache, hybrid search, multi-source summaries, shared chats) and how to test for them. Onyx is suggested as an open-source reference.

## Key takeaways

- Access control has already failed once restricted text reaches the LLM; a system prompt asking the model to respect permissions does not fix it. Enforce permissions before chunks enter the context, and deny by default when permission metadata is missing or can't be verified.
- Post-filtering (check each top-k chunk's source document) is simple but hurts recall: users with narrow access may need many more candidates to get k allowed results.
- Pre-filtering stores an ACL on each chunk (tenant ID, document ID, allowed groups) and filters inside the vector search using the user's tenant and groups from trusted identity, so top-k is chosen only from eligible chunks. The ACL must reflect effective permissions: folder inheritance, per-user grants and explicit denies.
- Permissions change independently of content: process permission-change events, run a periodic reconciliation job for missed events, and note that a permission-only change needs no re-embedding.
- Best of both: pre-filter with indexed ACLs, then verify the few candidates against the source or an authorization service, so a revocation is honoured even while the index is stale.
- Other leak paths: scope semantic-cache lookups by user and permission context, filter the keyword side of hybrid search too, restrict multi-source summaries to users allowed to see every source, and access-check shared chats. Test by running one query as two users, then revoking access and repeating with a warm cache, inspecting the retrieved context, not just the answer.

## Links

- [How to build permission-aware RAG systems](https://blog.dailydoseofds.com/p/how-to-build-permission-aware-rag) — The post itself, with visuals comparing post-filtering and pre-filtering results.
- Onyx repository — Open-source enterprise search and RAG platform (about 34k stars) that connects to Google Drive, Slack and Confluence, syncs document permissions and group memberships for supported connectors, and exposes its index to agents over an MCP server with a scoped user token. (not read: from issue text; redirect-only link)

## Packages and tools

- [Onyx](https://github.com/onyx-dot-app/onyx) — Open-source enterprise search and RAG platform with permission syncing from source connectors and an MCP server. · area: ai-llm

## Worth learning next

- Designing an ACL metadata schema and filter for a vector store (pgvector or OpenSearch) in a multi-tenant Node.js service, with deny-by-default.
- Relationship-based authorization services (Zanzibar-style, such as OpenFGA) as the post-filter check for retrieved documents.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-build-permission-aware-rag
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2aa6c6de227f6c)
