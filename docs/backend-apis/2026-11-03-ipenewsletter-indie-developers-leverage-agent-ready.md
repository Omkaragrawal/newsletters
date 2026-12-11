---
title: "Indie Developers Have Leverage. Here's How to Use It."
source: "Last Week in Plain English"
date: 2026-11-03
topic: backend-apis
tags: [api-design, coding-agents, idempotency, developer-experience]
link: "https://ipenewsletter.substack.com/p/ai-gave-indie-developers-leverage-how-to-use-it"
---

## Summary

Argues that AI coding agents make "build it ourselves" a real alternative to paid SaaS dependencies, giving small teams leverage over vendors and competitors. The most technical part is a checklist for making a product's data migration easy for AI agents: per-competitor migration guides, headless import/export, dry runs and audits, resumable idempotent jobs, and structured errors. It closes with notes on how AI assistants discover and recommend developer products, plus a short news roundup.

## Key takeaways

- Re-evaluate licensed components and SaaS you pay for; an agent-built replacement can be cheaper and better fit to your needs.
- Expose import/export through documented APIs, a CLI or an MCP server so agents never have to scrape a UI; publish exact CSV formats and field mappings.
- Offer a dry-run endpoint and a post-migration audit that compares source and destination counts and lists failed items.
- Make migrations pausable and retryable: stable external IDs, idempotent upserts, persistent job IDs and checkpoints.
- Return structured errors with a machine-readable code, the affected record and field, a retryable flag and a fix hint instead of a bare 400.
- Roundup item: cleaning HTML (cheerio + node-html-markdown) before sending it to an LLM cut token use by about 90% while keeping tables and code.

## Worth learning next

- Idempotency keys and upsert patterns for bulk import APIs in Node.js.
- Designing machine-readable error formats (RFC 9457 Problem Details) for APIs used by agents.
