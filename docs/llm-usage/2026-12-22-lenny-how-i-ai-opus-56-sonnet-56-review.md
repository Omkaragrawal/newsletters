---
title: "How I AI: Opus 5.6 & Sonnet 5.6 review: Great code, terrible taste"
source: "Lenny's Newsletter (How I AI)"
date: 2026-12-22
topic: llm-usage
tags: [claude-code, coding-agents, llm-models, ai-assisted-coding, prompting]
link: "https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review"
gmail_thread: "1a29a73ae465a873"
---

## Summary

A solo How I AI episode that puts Claude Opus 5.6 and Sonnet 5.6 through a week of real work: one-shotting a Devin-style clone, an overnight AI platform build, billing fixes, video cuts and holiday 3D games. The verdict is that coding ability has outrun product and design taste, Sonnet is becoming the everyday workhorse at half Opus's price, and Opus is powerful but unpredictable unless tightly scoped. The email carries the episode's takeaways; the episode itself is audio/video.

## Key takeaways

- Run long autonomous agent jobs with a hard time limit, a spending cap and an evidence bar (for example "open a tested PR and document what's incomplete"); with those limits Opus 5.6 grew a platform from 967 to 1,235 passing tests overnight.
- Coding keeps improving because code is easy to verify; product judgment and visual taste are not, so "just make it good" fails without strong human direction or a real design system to follow.
- Opus works best with tight scope and explicit checkpoints; left loose it rewrote 27 courses without checking in and failed on five projects.
- Sonnet 5.6 did well on tactical, repeatable work (bug fixes, analytics, scaling five sample pages into 74) and should first inventory existing components, research and prior versions before writing.
- Start both models at high effort: medium effort consistently underperformed.
- Give the model references instead of greenfield prompts; an existing design system or a reference product made the output far more consistent.
- A multi-model workflow still wins: one model for planning and architecture, another for media, Claude models for heavy coding and execution.

## Links

- [Opus 5.6 & Sonnet 5.6 review: Great code, terrible taste](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review) — The episode page; the email links only to podcast players (YouTube, Spotify, Apple Podcasts) through redirects, so only the post itself is listed. (not read: from issue text)

## Packages and tools

- [Claude Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude) — Anthropic models reviewed: Opus for hard, long runs; Sonnet as the cheaper everyday coding model. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent used to drive the builds and local sessions. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, managed alongside Claude sessions in one of the builds. · area: ai-llm

## Worth learning next

- Write an "overnight run" brief for a coding agent on a Node.js service: time box, cost cap, test-based evidence bar and a TODO report.
- Build a small design/conventions doc (components, API patterns) that agents must follow, and compare output with and without it.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29a73ae465a873)
