---
title: "Community wins, Top 7 posts from last week, GitLab Transcend, and more!"
source: "DEV Community"
date: 2026-01-14
topic: databases
tags: [postgres, redis, caching, job-queues, frontend-frameworks, community-digest]
link: "https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1ho6"
gmail_thread: "19bb8f3870883027"
---

## Summary

The weekly DEV Community newsletter picks seven community posts. For a backend reader the standout is a write-up on replacing Redis with PostgreSQL features (UNLOGGED tables, LISTEN/NOTIFY, SKIP LOCKED queues), with honest numbers on where Postgres is slower. The rest covers building one app in a dozen frontend frameworks, an AI test generator built from Swagger specs, a from-scratch C++ game engine, a vanilla JS article viewer, startup lessons and why pluralising arbitrary nouns in code is a trap. The intro also promotes two DEV challenges and the sponsor's event (not covered here).

## Key takeaways

- Postgres can stand in for Redis in small to mid systems: UNLOGGED tables for cache, LISTEN/NOTIFY for pub/sub, `FOR UPDATE SKIP LOCKED` for a job queue, JSONB for sessions. Each single operation is slower (cache SET 0.08 ms vs 0.05 ms, pub/sub 3.1 ms vs 1.2 ms), but doing insert + invalidate + notify in one transaction was faster (about 2.2 ms vs 4 ms) and removed one moving part.
- Keep Redis when you need very high throughput, sub-millisecond latency, Redis-only data structures or a separately scaled cache tier.
- Feeding an OpenAPI spec (endpoints, params, bodies) into an LLM prompt is a cheap way to draft positive and negative API test scenarios; treat the output as a draft to review.
- Avoid generating plurals of arbitrary nouns; use a fixed noun ("2 items") or an ICU plural-category library that picks a form without inventing spellings.
- Framework choice depends on project size and team: React for hiring and ecosystem, Angular for large long-lived apps, Svelte for developer joy, Astro/Alpine for content sites.

## Links

- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1ho6) — The DEV Team's weekly roundup page for this issue, with the seven picks and comments from their authors.
- [I Built an App in Every Frontend Framework](https://dev.to/lissy93/i-built-an-app-in-every-frontend-framework-4a9g) — The same app built in about a dozen frameworks and compared on developer experience, viability and benchmarks; the verdict is that the right pick depends on project size and team needs.
- [The First Week at a Startup Taught Me More Than I Expected](https://dev.to/itsugo/the-first-week-at-a-startup-taught-me-more-than-i-expected-158a) — Startup roles blur, so adapting fast and keeping momentum matter more than titles; ambition has to stay flexible.
- [Building a Game Engine from Scratch Using C++](https://dev.to/montmont20z/building-a-game-engine-from-scratch-using-c-my-breakout-clone-journey-20d1) — Three months building a Breakout clone on DirectX 9 and Win32 without middleware; lessons on a state pattern for screens, swept collision detection and separating detection from resolution.
- [I Replaced Redis with PostgreSQL (and It's Faster)](https://dev.to/polliog/i-replaced-redis-with-postgresql-and-its-faster-4942) — Cache, pub/sub, job queue, sessions and rate limiting moved to Postgres on an RDS db.t3.medium; slower per operation but faster for combined transactional work and about $100 a month cheaper, with clear caveats on when Redis still wins.
- [From Swagger to Tests: An AI-Powered API Test Generator with Python](https://dev.to/m4rri4nne/from-swagger-to-tests-building-an-ai-powered-api-test-generator-with-python-3mf8) — A CLI that parses a Swagger/OpenAPI spec, builds a prompt and asks Gemini for positive and negative test scenarios, saving them to text files.
- [Vanilla HTML/CSS/JavaScript Markdown Article Viewer](https://dev.to/warren_jitsing_dd1c1d6fc6/vanilla-html-css-javascript-markdown-syntax-highlighting-mathjax-article-viewer-3f3e) — A self-hosted single-page Markdown viewer with a FastAPI backend and a framework-free frontend that adds syntax highlighting and MathJax.
- [A Story About Pluralization in Code: 2 Items vs 2 Boxes](https://dev.to/johneliud/a-story-about-pluralization-in-code-2-items-vs-2-boxes-371g) — Hand-written or AI pluralisation rules are slow and full of edge cases; use a controlled noun or a plural-category library such as ICU4J.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org) — Relational database used here as cache, pub/sub and job queue in place of Redis · area: databases-orms
- [Redis](https://redis.io) — In-memory data store; still the better fit for very high throughput or sub-millisecond needs · area: databases-orms
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework used as the article viewer's backend · area: web-frameworks
- [Typer](https://typer.tiangolo.com) — Python CLI framework used by the Swagger test generator · area: cli-terminal
- [Rich](https://github.com/Textualize/rich) — Python library for rich terminal output, used by the test generator · area: cli-terminal
- [ICU4J](https://github.com/unicode-org/icu) — ICU library for Java with plural-category rules for localised wording · area: utilities

## Worth learning next

- A Postgres-backed job queue with `FOR UPDATE SKIP LOCKED` in Node.js (for example pg-boss or graphile-worker) and how it compares with BullMQ on Redis.
- LISTEN/NOTIFY limits (payload size, no persistence) versus Kafka or Redis Streams for event fan-out.

## Source

- Issue on the web: https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1ho6
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb8f3870883027)
