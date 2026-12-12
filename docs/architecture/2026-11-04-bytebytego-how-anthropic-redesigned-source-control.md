---
title: "How Anthropic Redesigned Source Control"
source: "ByteByteGo"
date: 2026-11-04
topic: architecture
tags: [caching, ci, coding-agents, case-study]
link: "https://blog.bytebytego.com/p/how-anthropic-redesigned-source-control"
gmail_thread: "1a1a76a955aa49e0"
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

## Links

- [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control) — Anthropic's own engineering post on Scion. It explains that the team moved the monorepo off Git in five months with a server-centric design (history, blame, commits and merges run on the server and clients fetch only the objects they need) and reports roughly 200x less CPU and memory than the old Git mirror fleet, checkouts dropping from minutes to seconds and a 25% CPU capacity gain for CI.
- [Git Reference](https://git-scm.com/docs) — The index page of Git's official documentation, linking the man page for every command grouped by area (setup, branching and merging, debugging, plumbing) plus guides such as gittutorial and gitworkflows. The article uses it as background for terms like commits, trees and blobs and for the clone options Anthropic tried first.

## Packages and tools

- [Git](https://git-scm.com/) — Distributed version control; Anthropic used shallow clones, sparse checkouts, partial clones, seeds and hundreds of mirrors before replacing it for the monorepo. · area: devops-infra
- [Spanner](https://cloud.google.com/spanner) — Google's distributed SQL database where Scion stores changeset metadata and derived data, with file contents in object storage. · area: databases-orms
- [Sapling](https://sapling-scm.com/) — Meta's source control system, which the Anthropic post cites as prior art for a server-backed design. · area: devops-infra
- [Claude](https://www.anthropic.com/claude) — Anthropic's model, which wrote most of Scion's code while a team of seven steered the design. · area: ai-llm

## Worth learning next

- Content-addressable storage and cache hierarchies (CDN-style) for build artifacts or container layers.
- Protecting origins from cache-miss stampedes with request coalescing in a Node.js service.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-anthropic-redesigned-source-control
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a76a955aa49e0)
