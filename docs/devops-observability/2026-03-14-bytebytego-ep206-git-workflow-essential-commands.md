---
title: "EP206: Git Workflow: Essential Commands"
source: "ByteByteGo"
date: 2026-03-14
topic: devops-observability
tags: [git, version-control, caching, thundering-herd, xss, diffusion-models]
link: "https://blog.bytebytego.com/p/ep206-git-workflow-essential-commands"
gmail_thread: "19cecfcf014bcd01"
---

## Summary

The weekly ByteByteGo system design refresher with short visual explainers: where code lives after each common Git command, four ways a cache can fail and how to mitigate each, how the most common cyber attacks unfold step by step, and the two main ways AI models generate images (auto-regressive and diffusion). It also points to a video on five AI trends for 2026. The text is brief and the details live in the diagrams.

## Key takeaways

- Think of Git as moving code between four places: working directory, staging area, local repo and remote. `add` stages, `commit` saves locally, `push` uploads; `fetch` downloads without touching files, `merge` integrates, and `pull` is fetch plus merge; `stash apply` restores a stash and keeps it, `stash pop` restores and deletes it.
- Four cache failure modes: thundering herd (many keys expire at once; add random jitter to TTLs and shield the DB for non-core data), cache penetration (keys that exist nowhere; cache nulls or check a Bloom filter first), cache breakdown (one hot key expires; don't expire hot keys) and cache crash (cache down; use a circuit breaker or a clustered cache).
- Common attacks follow a sequence you can interrupt: phishing captures credentials on a spoofed login page, ransomware encrypts data from a malicious file, MitM intercepts traffic, SQL injection turns input like `117 OR 1=1` into a query that dumps a table, XSS runs injected scripts in other users' browsers, and zero-days run until a patch exists.
- Auto-regressive image models predict image tokens one at a time like text; diffusion models are trained to predict added noise and generate by denoising random noise step by step from coarse shapes to detail.

## Packages and tools

- [Git](https://git-scm.com/) — Distributed version control; the issue maps its everyday commands to where code ends up. · area: devops-infra

## Worth learning next

- `git rebase`, `reset` and `reflog`, the commands that rewrite or recover history and are not on the basic map.
- Cache stampede protection in a Node.js service with Redis: TTL jitter, request coalescing and probabilistic early refresh.
- Parameterised queries and output encoding in Node.js (pg placeholders, templating escapes) as the fixes for SQL injection and XSS.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep206-git-workflow-essential-commands
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cecfcf014bcd01)
