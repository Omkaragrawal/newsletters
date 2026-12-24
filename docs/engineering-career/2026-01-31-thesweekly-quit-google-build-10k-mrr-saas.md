---
title: "I Quit Google to Build a $10k MRR SaaS"
source: "The Software Engineer Weekly"
date: 2026-01-31
topic: engineering-career
tags: [saas, typescript, postgres, stripe, career]
link: "https://www.thesweekly.com/p/i-quit-google-to-build-a-10k-mrr"
gmail_thread: "19c147b939ad441c"
---

## Summary

A former Google engineer describes the first eight months of building Ferryman, a SaaS that cross-posts content from one "origin" social platform to the others. He shipped a tiny MVP that only posted from X, then widened it to X, LinkedIn, Threads, Mastodon and Bluesky and added media, threads, reposts and quote posts. The product is profitable at just over $500 MRR with about 200 users, and the post opens a public series on reaching $10k MRR. Much of the issue promotes the product and his other channels.

## Key takeaways

- Start from your own itch and the narrowest working slice: the MVP handled one source platform only, and expansion came after real users signed up.
- A small, fast-to-maintain stack keeps a solo builder's velocity high: TypeScript on both ends, serverless Postgres (Neon), Stripe for billing and Vercel for deploys.
- Give users an opt-out control inside their normal workflow (a `#noferry` hashtag) instead of a separate settings screen.
- Going from $0 to the first few hundred dollars of MRR is the hardest step; after that the work is refinement and adding value for existing users.

## Packages and tools

- [Neon](https://neon.tech) — Serverless Postgres used as the product's database. · area: databases-orms
- [Stripe](https://stripe.com) — Payments and subscription billing for the SaaS. · area: utilities
- [Vercel](https://vercel.com) — Hosting and deployment for the TypeScript app. · area: devops-infra
- [Linear](https://linear.app) — Issue tracker the author moved to after Telegram threads and a spreadsheet (also the issue's sponsor). · area: utilities

## Worth learning next

- Building a reliable cross-posting pipeline: per-platform API rate limits, retries and idempotency with a job queue in Node.js.
- Stripe subscription webhooks and keeping billing state consistent in Postgres.

## Source

- Issue on the web: https://www.thesweekly.com/p/i-quit-google-to-build-a-10k-mrr
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c147b939ad441c)
