---
title: "Every Developer Is Lying About Something, And AI Won't Fix It | DEV Digest"
source: "DEV Community"
date: 2026-05-26
topic: engineering-career
tags: [dev-community, burnout, embeddings, pgvector, digest]
link: ""
gmail_thread: "19e6095dfcfb2d9d"
---

## Summary

A DEV Community digest of six community posts. The lead essay argues that engineering culture hides uncertainty (juniors not admitting confusion, leads overpromising availability) and that AI tools cannot fix problems of honest communication. The most technical item is DEV's own write-up of rebuilding its feed with Gemini embeddings and pgvector. Others cover an on-device Gemma 4 journaling app for ADHD, an e-commerce platform built mostly with Copilot, tool fatigue, and a weekly wins thread.

## Key takeaways

- DEV's new feed mixes social signals with semantic similarity: user interests are embedded into the same vector space as posts (Gemini Embeddings 2 stored in pgvector), so relevant posts surface without losing community-driven discovery.
- Many engineering inefficiencies are human misrepresentations (unspoken confusion, overpromised capacity); AI coding tools speed up typing but not clarity, so honest communication remains a core skill.
- Keeping up with every new framework and model can turn curiosity into an unpaid second job; choose deliberately what to learn instead of chasing every release.
- A fully on-device app can still do semantic pattern-finding: Vestige runs Gemma 4 locally on 30-second voice notes and uses embeddings to track recurring habits and vocabulary drift.

## Links

- [Every Developer Is Lying About Something — And AI Won't Fix It](https://dev.to/sylwia-lask/every-developer-is-lying-about-something-and-ai-wont-fix-it-4im0) — Essay on how hidden uncertainty and overpromising in engineering teams create waste that AI cannot remove. (not read: fetch limit)
- [Vestige: A Gemma 4 brain tracker](https://dev.to/anchildress1/vestige-a-gemma-4-brain-tracker-that-wont-blow-smoke-up-your-ass-5caf) — ADHD-focused journaling app that turns short voice entries into behavioural patterns with a local Gemma 4 model and embeddings, no gamification. (not read: fetch limit)
- [What was your win this week!?](https://dev.to/devteam/what-was-your-win-this-week-2ohc) — DEV's weekly community thread for sharing small and large wins. (not read: fetch limit)
- [I built a production-grade e-commerce platform in 3 months with GitHub Copilot](https://dev.to/syedahmershah/i-built-a-production-grade-e-commerce-platform-in-3-months-github-copilot-was-my-co-founder-11m4) — Raw PHP and MySQL shop with Argon2id password hashing, layered CSRF protection and RBAC, most backend logic written with Copilot. (not read: fetch limit)
- [I used to get excited about new tools, now I feel tired](https://dev.to/harsh2644/i-used-to-get-excited-about-new-tools-now-i-feel-tired-1e18) — Reflection on how the pace of new frameworks and AI models turns curiosity into obligation and exhaustion. (not read: fetch limit)
- [How we're using Gemini Embeddings to build a smarter, community-driven feed on DEV](https://dev.to/devteam/how-were-using-gemini-embeddings-to-build-a-smarter-community-driven-feed-on-dev-1b9f) — DEV's engineering post on interest embeddings in pgvector, auditable wrapper classes for tracking feed performance, and multimodal plans. (not read: fetch limit)

## Packages and tools

- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector extension DEV uses to store post and interest embeddings for its feed. · area: databases-orms
- [Gemma](https://ai.google.dev/gemma) — Google's open-weight models; Gemma 4 runs on-device in the Vestige app. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant used to write most of the e-commerce backend. · area: ai-llm

## Worth learning next

- Sketch a feed ranker for a Node.js app that blends engagement signals with pgvector similarity between a user-interest embedding and item embeddings.
- Review where Argon2id and CSRF defences sit in your own auth flows.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6095dfcfb2d9d)
