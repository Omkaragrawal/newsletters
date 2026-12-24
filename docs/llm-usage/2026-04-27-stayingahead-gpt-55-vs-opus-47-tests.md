---
title: "is gpt better than claude?"
source: "Staying Ahead"
date: 2026-04-27
topic: llm-usage
tags: [model-comparison, claude, gpt, code-review, ai-coding, benchmarks]
link: "https://newsletter.stayingahead.com/p/opus-codex-round-2"
gmail_thread: "19dcef7c50c1874b"
---

## Summary

Vaibhav Sisinty pits GPT-5.5 against Claude Opus 4.7, released the same week, because the public benchmarks disagree (GPT-5.5 leads Terminal-Bench 2.0 at 82.7% vs 69.4%; Opus leads SWE-bench Pro at 64.3% vs 58.6%). Test 1 asks both models three architecture questions about the full Hono TypeScript codebase; test 2 asks them to audit a rate limiter with three planted bugs. Codebase reasoning is a tie, with each model finding real issues the other missed, while Opus finds all three planted bugs to GPT-5.5's one. The issue also lists three developer tools of the week.

## Key takeaways

- On a rate limiter with three planted bugs, Opus 4.7 found all three (non-atomic get/set race under concurrency, off-by-one in expiry cleanup, negative limits accepted) while GPT-5.5 found only the off-by-one and raised two false positives.
- The race condition is the classic one: read count, increment locally, write back; two concurrent requests overwrite each other and undercount, which only shows under load. Use an atomic increment (for example Redis INCR or a Lua script) in real rate limiters.
- On Hono, GPT-5.5 flagged the shared mutable Context that middleware mutates around `await next()`; Opus flagged the single-handler fast path that skips `compose()` and so gives middleware different `next()` semantics.
- Opus spent its effort on orientation via two parallel subagents (34 and 49 tool calls) before answering; GPT-5.5 started with a broad regex search.
- Benchmarks split, both vendors dispute each other's eval setups, and each model caught bugs the other missed, so the author keeps running both for reviews.

## Links

- [Introducing GPT-5.5](https://openai.com/index/introducing-gpt-5-5/) — OpenAI's launch post for GPT-5.5 with its benchmark results, including Terminal-Bench 2.0. (not read: fetch limit)
- [Last edition: Opus vs Codex on the same bug set](https://newsletter.stayingahead.com/p/opus-codex-winner) — The earlier test where the bugs only one model caught were exactly the ones that would have shipped; see also the [note on it](../llm-usage/2026-02-09-stayingahead-opus-codex-code-review-winner.md). (not read: fetch limit)

## Packages and tools

- [Hono](https://www.npmjs.com/package/hono) — Small multi-runtime TypeScript web framework, used as the test codebase · area: web-frameworks
- [GitBar](https://gitbar.app/) — macOS menu bar app that shows open pull requests from GitHub, GitLab and Azure DevOps with notifications and multiple accounts · area: cli-terminal
- [Logic](https://logic.inc/) — Describe an AI agent in plain English and get a typed, tested, versioned REST endpoint, with model routing, prompt versioning and observability · area: ai-llm
- [CodeCanary](https://www.codecanary.ai/) — AI product engineer that watches PostHog session replays, flags bugs and drop-offs, and can open A/B experiment PRs · area: ai-llm

## Worth learning next

- Writing an atomic sliding-window rate limiter in Node.js with Redis (INCR or a Lua script) and testing it under concurrent load.
- Hono's middleware composition (`compose()`, `next()`, Context) and where to hook distributed tracing.
- Running two models as independent reviewers in CI and comparing their findings.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/opus-codex-round-2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dcef7c50c1874b)
