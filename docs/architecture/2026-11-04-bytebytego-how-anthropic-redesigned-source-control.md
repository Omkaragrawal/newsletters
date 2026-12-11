---
title: "How Anthropic Redesigned Source Control"
source: "ByteByteGo"
date: 2026-11-04
topic: architecture
tags: [caching, ci, coding-agents, case-study]
link: "https://blog.bytebytego.com/p/how-anthropic-redesigned-source-control"
---

## Summary

Explains Scion, the source control system Anthropic built when agent-generated changes (from about 2,500 to over 30,000 merges a day) and around 25 million CI checkouts a day overwhelmed a Git-based setup of seeds and hundreds of mirrors. Scion inverts Git's model: the server handles history queries, diffs, commits, merges and rebases, while a thin client keeps a limited cache and materializes files. Content-addressed immutable objects make a layered cache hierarchy simple and safe.

## Key takeaways

- Git's strength, a self-contained local repository, becomes pure transfer and storage cost when clients are always-online automated jobs; naive checkouts would have meant hundreds of PB of traffic per day.
- Shallow, sparse and partial clones plus mirrors helped but required keeping many mirrors in sync and made history-dependent operations hard.
- Client-server asymmetry: tools ask the service (e.g. for blame) instead of building local history, and commits are created server-side with no push step.
- Changesets record changed files relative to the first parent; metadata lives in Spanner and compressed contents in object storage, so a change never processes the whole repo.
- Content addressing makes objects immutable, so caches need no freshness checks; a per-node daemon, a regional cache and the authoritative servers all share one object-request interface, with strict boundaries so a cache failure doesn't stampede the origin.
- A team of seven built it with Claude writing most code; engineers focused on system-level trade-offs and steering the agent.

## Worth learning next

- Content-addressable storage and cache hierarchies (CDN-style) for build artifacts or container layers.
- Protecting origins from cache-miss stampedes with request coalescing in a Node.js service.
