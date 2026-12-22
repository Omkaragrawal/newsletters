---
title: "Security in the AI era, Why has Shopify dropped React Native, FTS for PostgreSQL and many more in Architecture Weekly #204"
source: "Software Architecture Weekly"
date: 2026-10-05
topic: architecture
tags: [architecture-digest, postgres, full-text-search, payments, mcp, ai-evals]
link: "https://softwarearchitectureweekly.substack.com/p/security-in-the-ai-era-why-has-shopify"
gmail_thread: "1a10cd7b24776cf4"
---

## Summary

Issue #204 of Vladimir Ivanov's curated architecture digest, with each item rated as hardcore, applicable now or introductory. Highlights: Cloudflare on security in the AI era, why Shopify dropped React Native, and PlanetScale's TIN full-text index for PostgreSQL. Follow-ups cover how payment companies avoid losing money, a reading of a GCP incident report, Uber's MCP Gateway, agent evaluations and what AI removes from engineering work. The issue ends with the author's own paid case studies. Article links in the email are redirect-only, so they are not listed.

## Key takeaways

- PlanetScale's TIN index for Postgres does native full-text search keyed on `ctid` (the physical tuple id) instead of the artificial document ids engines like Lucene use, which it claims is much faster; the article covers the trade-offs that come with relying on physical row locations.
- Payments that "never lose a penny" rest on a double-entry ledger, idempotency and compensation steps (the author calls payments and reconciliation the hardest part of his time at Bolt).
- Uber built an MCP Gateway because many teams writing their own MCP integrations hurt maintainability; the gateway standardises servers and adds routing and service discovery.
- Agent quality assurance combines golden sets, trajectory tests, LLM-as-judge and human review.
- On a GCP network-upgrade incident report, Lorin Hochstein argues that "train engineers" cannot be the main action item; the system should be changed so one human error cannot cause an outage.
- Cloudflare describes its approach to security in the AI era, including threat intelligence shipped to all customers and AI-driven penetration testing of its own systems.
- Shopify, long the biggest promoter of React Native, has moved away from it; the curator links this to agentic development changing how teams evaluate technology.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database that gains a new full-text index type from PlanetScale · area: databases-orms

## Worth learning next

- Double-entry ledger design and idempotency keys for payment and webhook pipelines
- Postgres full-text search options (tsvector/GIN vs newer index types)

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/security-in-the-ai-era-why-has-shopify
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10cd7b24776cf4)
