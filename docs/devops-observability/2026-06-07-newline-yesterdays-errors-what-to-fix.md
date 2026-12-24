---
title: "Yesterday's errors tell me what to fix today"
source: "newline"
date: 2026-06-07
topic: devops-observability
tags: [error-tracking, sentry, ai-agents, bug-triage, prioritization]
link: ""
gmail_thread: "19ea082f3a75c26a"
---

## Summary

A short practical note on a scheduled "error analyst" agent that pulls yesterday's errors from Sentry (or logs) each weekday morning, clusters them by root cause, ranks them by impact and posts a brief to Slack or Linear. The point is to fix bugs in the order they hurt users, not the order someone complained, which surfaces silent high-frequency failures. It reuses the same pull, work, write-back plumbing as the mail series' earlier issue-triage agent. It ends with a promo for a paid in-person event, not covered here.

## Key takeaways

- Rank error clusters by impact (unique users affected x frequency), not raw count, and cluster errors that share a root cause before ranking.
- For the top three clusters, have the agent read the stack trace and give the likely cause and the file to start in, plus one sentence on the single thing to fix today.
- Report brand-new errors from the last 24 hours separately even at low volume: new and climbing is how outages begin.
- The agent can't know team context (an unfixable flaky third-party webhook, a low-volume error that hits the biggest customer, a nightly batch spike), so a human still makes the final call.

## Packages and tools

- [Sentry](https://sentry.io) — Error tracker the agent pulls yesterday's errors, counts and affected users from · area: observability
- [Slack](https://slack.com) — Destination channel for the morning error brief · area: utilities
- [Linear](https://linear.app) — Alternative destination for the brief as an issue · area: utilities

## Worth learning next

- Sentry issue grouping and fingerprinting, and how it differs from clustering by root cause
- Impact-based alerting (users affected) for a Node.js backend

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea082f3a75c26a)
