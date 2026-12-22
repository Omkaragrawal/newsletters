---
title: "DEV Community: Sharing DEV Followers Count on Github Profile | DEV Digest"
source: "DEV Community"
date: 2026-09-29
topic: security
tags: [prompt-injection, github-actions, open-source-funding, developer-wellbeing, digest]
link: ""
gmail_thread: "1a0ed1813ce84138"
---

## Summary

A DEV Community digest. The most useful item for backend work explains why prompt injection is the new SQL injection: LLMs mix data and instructions in one channel and cannot reliably separate them, and indirect injection (hidden text in documents or web pages) scales far beyond direct attacks. Other items: a Node.js script plus a scheduled GitHub Actions workflow that updates a profile README with follower counts, the .NET resilience library Polly introducing a maintenance fee for larger commercial users, and several reflective posts on burnout, losing the satisfaction of figuring things out when AI does it, and AI FOMO. A Hacktoberfest promo is included.

## Key takeaways

- Treat every document, page or tool output an LLM reads as untrusted input; indirect prompt injection is the realistic enterprise threat, and there is no single technical fix.
- A scheduled GitHub Actions job running a small Node.js script is an easy way to keep generated README content current without manual edits.
- Open-source sustainability models are shifting: a maintenance fee for commercial users above a revenue threshold, without changing the licence.
- Fundamentals (database efficiency, security) outlast tooling trends; chase strategic focus rather than every new release.

## Links

- Prompt Injection Is the New SQL Injection (and We're Not Ready) — why mixing data and instructions makes LLMs exploitable (not read: from issue text).
- Sharing DEV Followers Count on Github Profile — Node.js plus GitHub Actions to update a README daily (not read: from issue text).
- Polly Introduces an Open Source Maintenance Fee — new funding model for a popular .NET library (not read: from issue text).
- Something About Coding Stopped Feeling Good — on AI removing the satisfying friction of problem-solving (not read: from issue text).
- Dear Coder: Open This If You're Feeling AI FOMO — focus on fundamentals over hype (not read: from issue text).
- Article links in the digest were tracking redirects that could not be resolved.

## Worth learning next

- Defences for LLM apps: privilege separation, output validation, human approval for side effects.
- Scheduled workflows and commit-back patterns in GitHub Actions.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ed1813ce84138)
