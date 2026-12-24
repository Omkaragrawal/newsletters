---
title: "Too cheap to be good? Think again. | DEV Digest"
source: "DEV Community Digest"
date: 2026-06-26
topic: devops-observability
tags: [caddy, self-hosting, cloud-cost, polling, ai-generated-code, javascript]
link: ""
gmail_thread: "19f001c114f78e8b"
---

## Summary

A DEV Community digest with seven picks. The lead post replaces a traditional server control panel with Caddy plus shell scripts and tests eight AI toolsets on designing that setup. Others cover the JavaScript features landing in ECMAScript 2026, writing specs for coding agents, an idle Node.js polling loop that ran up a $3,000 AWS bill, the "last 20%" of AI-generated code, and an open-source tool that tracks brand mentions in LLM answers. One home-office setup post is off-topic.

## Key takeaways

- A polling loop with no backoff keeps querying the database and sending network traffic while the queue is empty, which can run up a large AWS bill (about $3,000 in the story) without throwing a single error; treat cost as a metric, and back off or switch to event-driven consumption.
- A hosting control panel can be swapped for Caddy and a few shell scripts; in the author's test of eight AI toolsets designing that setup, a cheap option was the only one whose result was production-ready.
- ES2026 brings incremental improvements, including `getOrInsert` on Map and better iterator helpers.
- AI tools produce the happy-path core fast, but edge cases, network failures and domain rules (the last 20%) still take most of the time.
- Coding agents reward written specs: with fragmented workdays, document-first plans keep agent work consistent between interruptions.

## Links

- [Too cheap to be good? Think again.](https://dev.to/pascal_cescato_692b7a8a20/too-cheap-to-be-good-think-again-4nj0) — Replacing server control panels with Caddy and custom scripts, and comparing eight AI toolsets at architecting it. (not read: fetch limit)
- [7 New JavaScript Features (And 2 I'm Still Waiting For)](https://dev.to/sylwia-lask/7-new-javascript-features-and-2-im-still-waiting-for-2ck8) — Seven ES2026 additions such as Map `getOrInsert` and iterator improvements, plus two features still missing. (not read: fetch limit)
- [Coding Agents Made Me Take Specs Seriously](https://dev.to/rubenglez/coding-agents-made-me-take-specs-seriously-2fi6) — Moving from intuitive coding sessions to spec-driven work with agents to cope with a fragmented schedule. (not read: fetch limit)
- [The Node.js Mistake That Cost My Client $3,000 in AWS Bills](https://dev.to/manolito99/the-nodejs-mistake-that-cost-my-client-3000-in-aws-bills-30a5) — An unthrottled polling loop that burned money while idle, and how delays or event-driven design fix it. (not read: fetch limit)
- [The 80/20 Rule of AI Code — Why the Last 20% Takes 80% of Your Time](https://dev.to/harsh2644/the-8020-rule-of-ai-code-why-the-last-20-takes-80-of-your-time-3pcg) — Why edge cases, failure handling and business logic still eat the time AI saves on scaffolding. (not read: fetch limit)
- [The LLM Visibility Tools Cost $79/Month. Mine is Open Source.](https://dev.to/dannwaneri/the-llm-visibility-tools-cost-79month-mine-is-open-source-29hb) — An open-source tracker that queries LLM APIs directly to measure how often a brand is cited in AI answers. (not read: fetch limit)
- [I'm moving house - What gadgets, furniture and whatnot do I need for The Ultimate Setup?](https://dev.to/thormeier/im-moving-house-what-gadgets-furniture-and-whatnot-do-i-need-for-the-ultimate-setup-5bp9) — A discussion post on home-office and workshop setups. (not read: fetch limit)

## Packages and tools

- [Caddy](https://github.com/caddyserver/caddy) — Web server with automatic HTTPS, used here in place of a hosting control panel. · area: http-networking

## Worth learning next

- Backoff, long polling and event-driven consumers (SQS long polling, Kafka consumers) as cheaper alternatives to tight polling loops in Node.js.
- Adding cost dashboards and billing alerts next to latency and error metrics.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f001c114f78e8b)
