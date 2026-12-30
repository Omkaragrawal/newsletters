---
title: "115 Engineering Foundations Every AI Engineer Should Master in 2027"
source: "AI Engineering Insider"
date: 2026-12-28
topic: system-design
tags: [system-design, git, interview-prep, rate-limiting, idempotency]
link: "https://aiengineeringinsider.substack.com/p/115-engineering-foundations-every"
gmail_thread: "1a2b9916994fb521"
---

## Summary

A skim-and-mark checklist of the software engineering basics that AI engineering interviews and first jobs still test, written as one line per item where the line is usually the common mistake. The free part covers 20 Git commands and 20 system design concepts, framing an LLM product as a web product with one very slow, very expensive dependency. The remaining sections (to reach 115) are in a paid PDF guide.

## Key takeaways

- Treat an LLM product as a normal web service with one slow, costly dependency: most web lessons still apply, but load balancing must change, because one request may take 200 ms and the next 40 s, so balance on queue depth, not round robin.
- Rate-limit LLM APIs by tokens as well as requests, and keep counters in one shared place; per-instance counters on ten instances give every client ten times the limit.
- Put tenant and permission scope in every cache key, or one customer can read another customer's cached answer.
- Small numbers worth remembering: going from 10 to 11 cache nodes moves about 9% of keys with consistent hashing and about 91% with modulo; three layers each retrying three times turn one request into 27 calls; you cannot promise 99.99% on a 99.9% dependency.
- Other one-liners: add idempotency keys to every unsafe request, commit queue offsets only after the work is done, use cursors instead of large OFFSETs, never share one database between services, trust X-Forwarded-For only from your own proxy, and page on what users feel.
- Git habits that prevent the classic disasters: `--force-with-lease` instead of `--force`, `git add -p` instead of `git add .`, rebase only branches nobody else has built on, `git revert` for anything on main, `git diff --staged` after staging, and tag the commit behind every deployed model.
- A full disk with free space in `df` can be inode exhaustion from millions of tiny files.

## Links

- The Engineer's Foundations Handbook 2027 — The newsletter's own book; marketing for the paid guide, listed only for completeness. (not read: from issue text; redirect-only link)

## Packages and tools

- [Git](https://git-scm.com/) — Version control; the post's 20-command section with the usual mistakes. · area: cli-terminal
- [PostgreSQL](https://www.postgresql.org/) — Recommended default database; check indexes with EXPLAIN ANALYZE. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — NoSQL option mentioned in the DynamoDB vs RDS interview question. · area: databases-orms
- [Amazon RDS](https://aws.amazon.com/rds/) — Managed relational database, the other side of that question. · area: databases-orms

## Worth learning next

- Queue-depth or least-outstanding-requests load balancing for LLM-backed endpoints in a Node.js service.
- Token-based rate limiting with a shared Redis counter for an LLM API gateway.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/115-engineering-foundations-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b9916994fb521)
