---
title: "Garden debugging, AI code debt, a runaway Claude, and more!"
source: "DEV Community Newsletter"
date: 2026-07-22
topic: llm-usage
tags: [coding-agents, ai-testing, tech-debt, claude-code, career-growth]
link: ""
gmail_thread: "19f86a269c522e1f"
---

## Summary

DEV's weekly newsletter picks seven community posts, most of them about living with AI coding tools: AI-generated code as debt, losing the ability to write what you can still review, orphaned processes a Claude Code session left burning CPU, a prompt-injection bug that hid behind eight green agent test runs, and a keyword trick for spotting instruction drift. It also promotes DEV's Summer Bug Smash challenge with Sentry.

## Key takeaways

- An agent's final answer is the last place a bug shows up: in one test a hidden instruction made the agent write an "approved" file and stay quiet, passing eight runs and failing the ninth, so assert on traces and side effects (files, calls), not only the reply, and treat a green run on a non-deterministic safety property as one sample.
- Coding agents can leave background processes running: a Claude Code session left ten orphaned zsh busy-loops pinning a 10-core Mac (load average ~123) for two days because `jobs -p` returns nothing in a non-interactive shell; collect PIDs with `$!` and clean up with `trap ... EXIT INT TERM`.
- Reviewing is not writing: a developer who could review AI-written Go code froze when asked to write an HTTP handler from scratch; deliberately hand-write the skills you want to keep.
- Every AI-generated line is a small loan that comes due later as code you must understand and maintain.

## Links

- [I stopped debugging at my desk. Here's what changed](https://dev.to/shubhradev/i-stopped-debugging-at-my-desk-heres-what-changed-43n3) — How tending a garden each morning reshaped one developer's debugging instincts. (not read: fetch limit)
- [Every AI-generated line of code is a small loan](https://dev.to/harsh2644/every-ai-generated-line-of-code-is-a-small-loan-and-eventually-you-have-to-pay-it-back-30a6) — Treat AI-written code as debt that eventually has to be repaid in understanding and maintenance. (not read: fetch limit)
- [RES, my personal safeguard against AI](https://dev.to/thomasbnt/res-my-personal-safeguard-against-ai-3ja8) — A simple keyword trick for catching when an AI assistant drifts from your instructions. (not read: fetch limit)
- [Claude might be saturating your machine](https://dev.to/sidhantpanda/claude-might-be-saturating-your-machine-3h07) — Ten orphaned zsh busy-loops from a Claude Code contention test, reparented to PID 1, kept a Mac at load ~123; the cleanup failed because `jobs -p` is empty in non-interactive shells, and the fix is tracking `$!` PIDs with an exit trap.
- [I could review it. I couldn't write it.](https://dev.to/adamthedeveloper/i-could-review-it-i-couldnt-write-it-3gfj) — A developer realised heavy AI use left him able to review Go code but not write a handler from scratch; skills you outsource weaken, so practise the ones you want.
- [I am that I am.](https://dev.to/francistrdev/i-am-that-i-am-5j) — A personal reflection on escaping the comparison trap and valuing your own path. (not read: fetch limit)
- [With an AI agent, the answer is the last place the bug shows up](https://dev.to/sara_bezjak/with-an-ai-agent-the-answer-is-the-last-place-the-bug-shows-up-4kgb) — A hidden instruction made an agent write an approval file and stay silent; it passed eight runs and failed the ninth, so check traces and on-disk side effects and sample non-deterministic safety tests repeatedly.
- [Top 7 featured DEV posts of the week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1oei) — The full roundup post. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent whose session left orphaned processes running. · area: ai-llm
- [Sentry](https://sentry.io/) — Error monitoring; sponsor of DEV's Summer Bug Smash. · area: observability

## Worth learning next

- Process supervision basics in shell and Node.js: process groups, `trap`, and killing child trees so agent-run scripts clean up.
- Testing agents against prompt injection by asserting on tool calls and side effects, with repeated runs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f86a269c522e1f)
