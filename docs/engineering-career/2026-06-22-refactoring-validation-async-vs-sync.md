---
title: "Validation, async vs sync, and weekly readings!"
source: "Refactoring"
date: 2026-06-22
topic: engineering-career
tags: [ai-coding-agents, code-review, async-communication, remote-work, engineering-leadership]
link: "https://refactoring.fm/p/validation-async-vs-sync-and-weekly"
gmail_thread: "19eee21bd1de6d28"
---

## Summary

A Monday Ideas edition with two short ideas and three recommended readings. First, the author describes how validation has become his main bottleneck while running the open-source Tolaria project with AI agents: every AI-completed task ships as an alpha and is reviewed in batches into four outcomes. Second, from an interview with Doist's CTO, a practical rule for choosing between async and sync communication in a long-running remote company. The readings cover engineering discipline with AI code, updated leadership rules for the agent era, and humans designing the loops agents work in.

## Key takeaways

- When agents write the code, review becomes the bottleneck: sort each finished task into "release", "~90%, tweak it yourself", "incomplete but useful, release and file a follow-up" or "rework with a QA note".
- Batch reviews at fixed times (morning for overnight work, after lunch, before evening) and queue enough work for agents to run overnight.
- Keep specs light and bias toward releasing useful partial progress; user feedback often steers the product faster than waiting for a perfect first pass.
- Async-first is not async-only: if a disagreement isn't converging after a few rounds, move to a call (Doist settled a multi-day thread in a 14-minute meeting).
- Good async candidates are focused, well-bounded topics and status updates; blank-canvas or contested topics with many iterations are better done synchronously.

## Links

- [How I Run the Tolaria Project](https://refactoring.fm/p/how-i-run-the-tolaria-project) — The author's fuller write-up of running Tolaria as an open-source project with AI agents doing most implementation and the human acting as reviewer and releaser. (not read: fetch limit)
- [AI Demands More Engineering Discipline. Not Less](https://charity.wtf/2026/06/15/ai-demands-more-engineering-discipline-not-less-xpost/) — Charity Majors argues that a software team's real product is shared understanding, which AI-generated code can erode at scale, so rigour matters more now. (not read: fetch limit)
- [Revised Rules of Engineering Leadership](https://lethain.com/revised-rules-of-engineering-leadership/) — Will Larson updates classic engineering leadership rules for the agent era, with takes on migrations, domain expertise and harnesses, plus practical examples. (not read: fetch limit)
- [Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html) — Kief Morris, on Martin Fowler's site, argues humans should design and improve the build-test-learn loop agents run in rather than micromanage every generated line. (not read: fetch limit)

## Packages and tools

- [Tolaria](https://refactoring.fm/p/how-i-run-the-tolaria-project) — The author's open-source project, built largely by AI agents with alpha releases per task. · area: utilities
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used here for final manual tweaks on near-done tasks. · area: ai-llm

## Worth learning next

- Designing a review pipeline for AI-generated pull requests (alpha channels, batch review, rework labels) in a Node.js service.
- Writing async decision docs that converge, and knowing when to switch to a meeting.

## Source

- Issue on the web: https://refactoring.fm/p/validation-async-vs-sync-and-weekly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eee21bd1de6d28)
