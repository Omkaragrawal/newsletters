---
title: "One System Design Question, Three Answers: Mid-Level vs Senior vs Staff Engineer"
source: "System Design Nuggets"
date: 2026-12-30
topic: system-design
tags: [url-shortener, interview-prep, staff-engineer, id-generation, estimation]
link: "https://designgurus.substack.com/p/one-system-design-question-three"
gmail_thread: "1a2c51c6e6540f5a"
---

## Summary

A side-by-side guide to how mid-level, senior and staff candidates answer the same URL shortener question, at six moments of the interview. The diagrams end up almost identical; the levels differ in what each candidate says while drawing. The email covers the problem numbers and the first two moments, framing the requirements and generating the short code; the post continues with the other four moments and how to move up a level.

## Key takeaways

- Asking who gets hurt when it fails sets the priorities that numbers alone can't: if links are printed on posters and packaging, "a link that exists must keep working" becomes the rule that settles later choices.
- The levels show a pattern: mid-level lists features with no priorities, senior asks for numbers and turns them into a target (read-heavy, redirects under 50 ms), staff does both quickly and spends the saved time on failure and impact.
- The numbers here are small (100 million links a month is about 39 writes/s and 3,900 reads/s at 100 opens per link, 500 bytes each, about 6 billion links and 3 TB over five years); noticing they aren't frightening is part of a good answer.
- Short codes: a truncated hash can collide; a counter with per-server blocks of 1,000 avoids collisions but makes codes guessable; random 7-character base62 codes (about 3.5 trillion) with a unique constraint and `ON CONFLICT (code) DO NOTHING` are both safer and simpler, needing a retry only about once in 590 inserts even at 6 billion links.
- More experience often means picking the simple option that is safe, not a more complex design; and random codes are not access control, so a private document still needs a login.

## Links

- [One System Design Question, Three Answers: Mid-Level vs Senior vs Staff Engineer](https://designgurus.substack.com/p/one-system-design-question-three) — The post itself; beyond the email it covers the remaining four moments of the interview (storage, caching and scaling, failure handling, wrap-up) and advice on moving up a level. (not read: from issue text)

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — The example's links table relies on a unique constraint and INSERT ... ON CONFLICT DO NOTHING to reject duplicate codes. · area: databases-orms

## Worth learning next

- ID generation trade-offs: random codes with uniqueness checks, counters with block allocation, Snowflake-style IDs, and the birthday-bound maths for collision rates.
- Practise stating impact-first requirements ("who suffers if this breaks?") before numbers in your own mock design interviews.
- Caching a read-heavy redirect path (CDN, Redis) and handling deleted or expired links.

## Source

- Issue on the web: https://designgurus.substack.com/p/one-system-design-question-three
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c51c6e6540f5a)
