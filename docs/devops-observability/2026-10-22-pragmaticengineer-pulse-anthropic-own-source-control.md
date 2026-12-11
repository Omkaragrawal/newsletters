---
title: "The Pulse: Anthropic builds its own source control system"
source: "The Pragmatic Engineer"
date: 2026-10-22
topic: devops-observability
tags: [developer-productivity, coding-agents, scalability, ci, case-study]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-builds-its-own"
---

## Summary

A free Pulse excerpt on why Anthropic moved its monorepo off Git onto an internal system called Scion, plus a new code review tool called Antique. Agent-driven development pushed merges from about 2,500 a day in May to over 30,000 a day by September, and CI alone caused around 25 million checkouts a day against a 25 GB working copy. The piece covers Scion's design (repository server nodes, changesets in Spanner, blobs in Cloud Storage, Rust client and server), how Big Tech left Git earlier (Google's Piper, Meta's Sapling and Mononoke), and the controversy over Scion closely copying Mononoke's data model without credit.

## Key takeaways

- Once agents write most code, the bottleneck moves to human-scale infrastructure: source control, builds and CI. About 3,000 staff running 10-15 parallel agents each produce output closer to a 35,000-70,000 person company.
- Git's design assumes clients go offline; with always-online clients that assumption makes checkouts inefficient. Scaling Git with mirrors stopped working once the repo outgrew mirror disk capacity.
- Scion stores changesets in Spanner (with extra replicas and multi-region replication), blobs in GCS with soft deletes and full backups, and relies on content-addressed immutable data so caching tiers absorb most load; it has not needed to autoscale despite 10x growth.
- A team of seven built and runs it (four on core server/client, three on code search and merge queues); the migration reached 100% of the monorepo by forcing cutover at ~99% coverage and using Claude to fix the long tail.
- Losing Git also meant losing GitHub code review, so a replacement review platform (Go backend, React frontend) had to be built.
- Most teams do not need to leave Git; new vendors (Entire, Cursor Origin, Code Storage) are pitching Git-compatible hosting for agent-scale volumes.

## Worth learning next

- How content-addressed storage and immutable data make caching layers so effective.
- Merge queues and CI checkout optimisation (shallow and partial clones, sparse checkout) for busy repos.
