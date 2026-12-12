---
title: "Coding Challenge #148 - Developer Signal"
source: "Coding Challenges"
date: 2026-11-28
topic: nodejs
tags: [typescript, background-jobs, idempotency, rate-limiting, llm-enrichment]
link: "https://codingchallenges.substack.com/p/coding-challenge-148-developer-signal"
gmail_thread: "1a22168d7e5224d5"
---

## Summary

A step-by-step project brief to build a personal tech-news digest that ingests Hacker News, GitHub releases and RSS feeds on schedules, deduplicates and clusters items, enriches clusters with an LLM summary and ranks a daily digest per user's topics. It is built with TypeScript scheduled tasks on Trigger.dev, which the challenge was created in collaboration with, but the emphasis is on the reliability plumbing that turns fragile cron scripts into an unattended pipeline.

## Key takeaways

- Store ingested items with source, external id, canonical URL, title and timestamps; skip anything whose (source, external id) already exists.
- Run each collector as an independent scheduled task; a broken feed should be logged and skipped without failing the whole run or other collectors.
- Make writes idempotent: canonicalize URLs (strip UTM-style and ref tracking params) and derive an idempotency key from source plus external id so replays create no duplicates.
- Configure retries with exponential backoff for 5xx and 429 responses; fan per-item work out to child tasks behind a shared concurrency-limited queue per external API.
- Cluster items about the same event with a confidence score and threshold; keep the evidence links visible.
- LLM enrichment uses a structured output schema (headline, summary, why it matters), cites only the given item ids, returns an explicit "uncertain" flag, and is skipped when cluster membership hasn't changed.
- Rank with a documented normalized formula (e.g. 0.5 relevance + 0.3 recency + 0.2 source diversity) and tag runs with source/item ids so failed runs can be found and replayed in bulk.

## Links

- [Hacker News API](https://github.com/HackerNews/API) — Official docs for the public Hacker News data served through Firebase at `hacker-news.firebaseio.com/v0/`, with endpoints for items, users, the max item id, top/new/best/ask/show/job story lists and recent updates.
- [GitHub Releases API response for vercel/next.js](https://api.github.com/repos/vercel/next.js/releases) — A live JSON array of release objects to study before writing the collector; each has fields such as `tag_name`, `name`, `prerelease`, `published_at`, `html_url` and `body` with the release notes.
- [Coding Challenges Shared Solutions](https://github.com/CodingChallengesFYI/SharedSolutions) — Community GitHub repo where readers add links to their solutions; its Solutions folder has one markdown page per challenge (wc, JSON parser, Redis server, grep and more), and new entries come in by pull request.

## Packages and tools

- [@trigger.dev/sdk](https://www.npmjs.com/package/@trigger.dev/sdk) — TypeScript SDK for Trigger.dev, the open-source background jobs platform the challenge was written with; it provides `schedules.task()`, retries, queues with concurrency limits, `idempotencyKeys.create()` and run tags · area: messaging-queues
- [trigger.dev](https://www.npmjs.com/package/trigger.dev) — Trigger.dev CLI, run as `npx trigger.dev@latest dev` to execute tasks locally against the dashboard · area: cli-terminal
- [typescript](https://www.npmjs.com/package/typescript) — Language and compiler the tasks must be written in, since the SDK is TypeScript · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js, the React framework whose GitHub releases serve as the example feed to collect · area: web-frameworks

## Worth learning next

- Background job platforms for Node.js (BullMQ, Trigger.dev, Temporal) and their retry, concurrency and idempotency models.
- Structured outputs with JSON schema validation (Zod) for LLM calls in TypeScript.

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-148-developer-signal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22168d7e5224d5)
