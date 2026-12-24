---
title: "How Google Manages Trillions of Authorizations with Zanzibar"
source: "ByteByteGo"
date: 2026-01-27
topic: system-design
tags: [authorization, access-control, consistency, caching, distributed-systems, case-study]
link: "https://blog.bytebytego.com/p/how-google-manages-trillions-of-authorizations"
gmail_thread: "19c004eb78736704"
---

## Summary

A walkthrough of Zanzibar, Google's global authorization service behind Drive, YouTube, Photos, Calendar and Maps, which stores over two trillion permission records and answers more than 10 million checks per second. It covers the relation-tuple data model and userset rewrite rules, the "zookie" protocol that solves the "new enemy" ordering problem on top of Spanner, the distributed serving layer with caching and request deduplication, the Leopard index for deep group nesting, and the per-client isolation that kept it at 99.999% availability.

## Key takeaways

- Model every permission as a tuple `object#relation@user` (for example `doc:123#viewer@alice`) where the user can itself be a userset (`group:eng#member`), so group membership changes flow to documents without rewriting ACLs.
- Derive permissions with rewrite rules per namespace (editors are viewers, owners are editors, a document's viewers include its parent folder's viewers) using union, intersection and exclusion, instead of duplicating data.
- The "new enemy" problem: if you remove someone's access and then add content, a stale permission read can leak the new content. Zanzibar returns a consistency token (zookie) when content is written, and later checks must use permission data at least as fresh as that token.
- Because a zookie is a lower bound, not an exact time, the server can round evaluation timestamps to coarse buckets (1s or 10s), which makes many checks share cache entries.
- Hot-spot defences: consistent hashing so identical checks land on the same server's cache, a lock table that collapses concurrent identical requests into one, and reading a hot object's whole permission set once.
- About 99% of checks use slightly stale local replicas (median 3 ms, p95 9 ms); fresh checks have a p95 around 60 ms; writes have a median of 127 ms but are only 0.25% of traffic. Request hedging trims tail latency.
- Isolate tenants of a shared service with per-client CPU quotas, concurrency limits and client-scoped lock-table keys so one product's spike can't starve the others.

## Links

- [Zanzibar: Google's Consistent, Global Authorization System](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) — The 2019 USENIX ATC paper describing the data model, configuration language, zookie consistency protocol, Leopard index and production numbers. (not read: fetch limit)
- [Authentication vs Authorization: What's the Difference?](https://www.loginradius.com/blog/identity/authentication-vs-authorization) — Explainer on proving who a user is (authentication) versus deciding what they may access (authorization), listed as background. (not read: fetch limit)
- [Spanner: Google's Globally Distributed Database](https://research.google/pubs/spanner-googles-globally-distributed-database-2/) — The Spanner paper; TrueTime-based external consistency is what lets zookie timestamps respect real-time ordering across regions. (not read: fetch limit)

## Packages and tools

- [Google Spanner](https://cloud.google.com/spanner) — Globally distributed, externally consistent database that Zanzibar stores tuples in. · area: databases-orms

## Worth learning next

- Relationship-based access control (ReBAC) with an open-source Zanzibar-style engine (for example OpenFGA or SpiceDB, not covered in the issue) in a Node.js service, compared with role tables in Postgres.
- Consistency tokens and read-your-writes in your own services (for example passing a version or LSN with a write so later reads wait for it).

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-google-manages-trillions-of-authorizations
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c004eb78736704)
