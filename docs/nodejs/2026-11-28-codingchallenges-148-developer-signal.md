---
title: "Coding Challenge #148 - Developer Signal"
source: "Coding Challenges"
date: 2026-11-28
topic: nodejs
tags: [typescript, background-jobs, idempotency, rate-limiting, llm-enrichment]
link: "https://codingchallenges.substack.com/p/coding-challenge-148-developer-signal"
---

## Summary

A step-by-step project brief to build a personal tech-news digest that ingests Hacker News, GitHub releases and RSS feeds on schedules, deduplicates and clusters items, enriches clusters with an LLM summary and ranks a daily digest per user's topics. It is built with TypeScript scheduled tasks on Trigger.dev (the sponsor), but the emphasis is on the reliability plumbing that turns fragile cron scripts into an unattended pipeline.

## Key takeaways

- Store ingested items with source, external id, canonical URL, title and timestamps; skip anything whose (source, external id) already exists.
- Run each collector as an independent scheduled task; a broken feed should be logged and skipped without failing the whole run or other collectors.
- Make writes idempotent: canonicalize URLs (strip utm_* and ref params) and derive an idempotency key from source plus external id so replays create no duplicates.
- Configure retries with exponential backoff for 5xx and 429 responses; fan per-item work out to child tasks behind a shared concurrency-limited queue per external API.
- Cluster items about the same event with a confidence score and threshold; keep the evidence links visible.
- LLM enrichment uses a structured output schema (headline, summary, why it matters), cites only the given item ids, returns an explicit "uncertain" flag, and is skipped when cluster membership hasn't changed.
- Rank with a documented normalized formula (e.g. 0.5 relevance + 0.3 recency + 0.2 source diversity) and tag runs with source/item ids so failed runs can be found and replayed in bulk.

## Worth learning next

- Background job platforms for Node.js (BullMQ, Trigger.dev, Temporal) and their retry, concurrency and idempotency models.
- Structured outputs with JSON schema validation (Zod) for LLM calls in TypeScript.
