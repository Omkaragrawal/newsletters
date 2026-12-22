---
title: "EP225: Why Does Git Revert Cause Conflicts?"
source: "ByteByteGo"
date: 2026-09-12
topic: system-design
tags: [git, caching, encryption, load-balancing, claude-code]
link: "https://blog.bytebytego.com/p/ep225-why-does-git-revert-cause-conflicts"
gmail_thread: "1a096419c6e9ee1d"
---

## Summary

ByteByteGo's weekly refresher #225 with five short explainers: why `git revert` can conflict, twelve Claude Code features, symmetric vs asymmetric encryption, seven load balancer use cases, and four ways caches go wrong (thundering herd, penetration, breakdown, crash) with fixes. It ends with an announcement of live cohort courses.

## Key takeaways

- Fix cache failure modes deliberately: add random jitter to TTLs so keys don't expire together (thundering herd), cache nulls or use a Bloom filter for keys that exist nowhere (penetration), don't expire hot keys (breakdown), and use a circuit breaker plus a cache cluster for cache outages (crash).
- `git revert` creates a new commit undoing an old one without rewriting history; it conflicts when a later commit changed the same lines, so you resolve the file, stage it and continue the revert.
- Symmetric encryption (one shared key) is fast and used for bulk data; asymmetric (public/private pair) avoids sharing a secret upfront but is slow, so it's used for identity, authentication and key exchange.
- Load balancers do more than spread traffic: TLS termination, session persistence, failover away from unhealthy nodes, horizontal scaling, DDoS rate limiting and health monitoring.
- Claude Code features to know: CLAUDE.md, permissions, plan mode, checkpoints, skills, hooks (PreToolUse/PostToolUse), MCP, plugins, `/context`, slash commands, compaction and subagents.

## Links

- [EP225: Why Does Git Revert Cause Conflicts?](https://blog.bytebytego.com/p/ep225-why-does-git-revert-cause-conflicts) — The issue itself; its only outbound links are the sponsor slot and course promotion.

## Packages and tools

- [Git](https://git-scm.com) — Version control; `git revert` and conflict resolution explained · area: cli-terminal
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent whose twelve core features are listed · area: ai-llm

## Worth learning next

- Implement TTL jitter and request coalescing (single-flight) around a Redis cache in Node.js.
- How TLS combines asymmetric key exchange with symmetric session encryption.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep225-why-does-git-revert-cause-conflicts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a096419c6e9ee1d)
