---
title: "The Pulse: Anthropic builds its own source control system"
source: "The Pragmatic Engineer"
date: 2026-10-22
topic: devops-observability
tags: [developer-productivity, coding-agents, scalability, ci, case-study]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-builds-its-own"
gmail_thread: "1a1642e8a50d9e92"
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

## Links

- [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control) — Anthropic's own write-up: merges grew from about 2,500 to over 30,000 a day, so it replaced Git with Scion, a server-centric system that stores changesets on the server, relies on content-addressed tiered caching and sparse or virtual checkouts, and cut infrastructure CPU and memory needs about 200x versus its Git mirrors. A footnote now credits Meta's Mononoke and its Bonsai data model.
- [Perforce](https://en.wikipedia.org/wiki/Perforce) — Wikipedia's entry on Perforce Software, the Minneapolis company founded in 1995 whose first product was a version control system for large codebases and which has since grown through acquisitions into testing, lifecycle and planning tools.
- [Sapling at scale](https://sapling-scm.com/docs/scale/overview/) — Sapling's documentation on how it handles monorepos with tens of millions of files and commits and tens of thousands of contributors, the performance work behind that, and "commit cloud" backing up commits automatically.
- [Anthropic on GitHub](https://github.com/anthropics) — Anthropic's public GitHub organisation, where its community resources (skills, plugins, the Claude Code public repo) still live after the monorepo left Git (summary from the article)
- [Anthropic copied Mononoke (follow-up)](https://sunshowers.io/posts/anthropic-mononoke-2/) — The Mononoke creator's follow-up post arguing Scion deliberately copied Mononoke, including the Bonsai changeset model, and that the real problem is the missing credit; it notes Anthropic added attribution after the Hacker News discussion.
- [Mononoke Bonsai data model](https://github.com/facebook/sapling/blob/79071c2a3ea20c36ed71332608535e5801101bba/eden/mononoke/mononoke_types/serialization/bonsai.thrift#L50) — The Thrift definition of Mononoke's Bonsai changeset, the data model Scion is said to closely resemble (summary from the article)
- [Anthropic's added attribution](https://www.anthropic.com/research/redesigning-source-control#footnote-2) — A footnote in Anthropic's post on building its Scion version control system, clarifying that its reference to Sapling means Meta's server component Mononoke and crediting Mononoke with pioneering techniques Scion uses, notably the Bonsai data model.

## Packages and tools

- [Sapling](https://github.com/facebook/sapling) — Meta's open-source source control system built for its giant monorepo; started from Mercurial and moved to a client-server design · area: devops-infra
- [Mononoke](https://github.com/facebook/sapling/tree/main/eden/mononoke) — Sapling's open-source Rust server, built to accept thousands of commits an hour across millions of files; the design Scion is accused of copying · area: devops-infra
- [OSS Scanner](https://red.anthropic.com/oss-scanner/) — Free opt-in Anthropic service that periodically scans enrolled open-source projects for vulnerabilities with its strongest models; maintainers enrol via a config PR · area: security
- [OSS-Fuzz](https://github.com/google/oss-fuzz) — Google's continuous fuzzing service for open-source projects, named as the inspiration for OSS Scanner · area: security
- [Entire](https://entire.com/) — Git-compatible version control platform pitched for agent-scale code volumes, founded by GitHub's last CEO Thomas Dohmke · area: devops-infra
- [Cursor Origin](https://cursor.com/codebase) — Git-compatible code hosting pitched for AI-scale workloads · area: devops-infra
- [Code Storage](https://code.storage/) — Hosted Git service from The Pierre Computer Company for storing code produced by AI apps, with native Git access, TypeScript/Python/Go SDKs, webhooks and GitHub/GitLab/Bitbucket sync · area: devops-infra
- [Google Cloud Spanner](https://cloud.google.com/spanner) — Google's distributed SQL database where Scion stores changesets, run with extra replicas and multi-region replication · area: databases-orms
- [Google Cloud Storage](https://cloud.google.com/storage) — Object storage that holds Scion's file blobs, with soft deletes and full backups · area: devops-infra
- [Rust](https://www.rust-lang.org/) — Language used for both Scion's server and client · area: runtime
- [Go](https://go.dev/) — Backend language of Antique, Anthropic's new code review platform · area: runtime
- [React](https://www.npmjs.com/package/react) — Frontend library used for Antique's UI · area: frontend-ui
- [Mercurial](https://www.mercurial-scm.org/) — Distributed version control system Meta moved to before building Sapling · area: devops-infra
- [Git](https://git-scm.com/) — The version control system Anthropic left because offline-first design and mirror-based scaling broke at its volume · area: devops-infra
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent; Claude helped fix the long tail after the forced cutover to Scion · area: ai-llm

## Worth learning next

- How content-addressed storage and immutable data make caching layers so effective.
- Merge queues and CI checkout optimisation (shallow and partial clones, sparse checkout) for busy repos.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-builds-its-own
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1642e8a50d9e92)
