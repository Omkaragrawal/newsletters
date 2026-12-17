---
title: "Your AI prototype works. Is it ready for users?"
source: "newline"
date: 2026-12-11
topic: ai-engineering
tags: [production-readiness, authentication, row-level-security, observability, ai-cost]
link: "https://www.newline.co/@Dipen/from-ai-prototype-to-product-add-authentication-data-storage-and-monitoring--3cd077f4"
gmail_thread: "1a264ce9bf148472"
---

## Summary

A short audit for taking an LLM prototype to real users, built on three pillars: access, durable storage and monitoring. For each pillar you write down what exists, what is assumed and what breaks first, in that order. The email covers the audit itself; the linked article adds sessions vs JWT and a release check that simulates an inference timeout.

## Key takeaways

- Audit order: authentication, then persistence, then monitoring, and don't widen access while any of the three is still an assumption. For each, write what exists, what is assumed, and what breaks first.
- A login button doesn't protect the model route: the server must verify the user and check permissions before the model sees user data or spends tokens.
- In the database, row-level security policies (a WHERE clause matching rows the user owns) and table grants are separate controls; revoke default anonymous grants as well as writing the policy.
- Chat history needs relational tables (messages point to a conversation, conversations to a user) so a replay is one ordered query; a vector database only earns its place when similarity search is a feature.
- A chat route can return 200 while users wait too long or one account burns the token budget: track each model call's outcome, latency and token counts on a dashboard, but keep prompt and completion text out of routine logs (privacy, GDPR/CCPA).
- Move hard-coded API keys into a secret manager and keep them out of browser code.

## Links

- [From AI prototype to product: add authentication, data storage and monitoring](https://www.newline.co/@Dipen/from-ai-prototype-to-product-add-authentication-data-storage-and-monitoring--3cd077f4) — The full article behind the email; only its teaser loaded, which frames auth, storage and monitoring as launch checklist items. The email says it also covers choosing sessions vs JWT and a timeout-simulation release check. (not read: paywall)

## Worth learning next

- Postgres row-level security with a per-request user id (for example via `SET LOCAL` in a transaction) for a Node.js API.
- Instrumenting LLM calls with OpenTelemetry spans that record tokens, latency and cost but not prompt text.

## Source

- Issue on the web: https://www.newline.co/@Dipen/from-ai-prototype-to-product-add-authentication-data-storage-and-monitoring--3cd077f4
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a264ce9bf148472)
