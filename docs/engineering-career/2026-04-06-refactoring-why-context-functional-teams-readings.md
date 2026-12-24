---
title: "\"Why\" context, functional teams, and weekly readings"
source: "Refactoring"
date: 2026-04-06
topic: engineering-career
tags: [context-engineering, team-structure, code-review, ai-adoption, writing]
link: "https://refactoring.fm/p/why-context-functional-teams-and"
gmail_thread: "19d61a3804ee08fc"
---

## Summary

This Monday Ideas edition from Luca Rossi has two ideas and a reading list. First, AI coding context usually covers the what (PRDs, specs) and the how (conventions), but tasks like finding architecture improvements or shaping strategy also need the why: principles, business domain, goals and past decisions. Second, from an interview with Doist's CTO, how organising engineering into functional teams (Android, iOS, backend...) with quarterly project squads trades long-lived feature ownership for depth and agility. The readings cover how review layers slow delivery, the new "middle loop" of verifying AI output, why not to let AI write for you, and team meetings for sharing AI discoveries.

## Key takeaways

- Each added layer of approval makes delivery roughly 10x slower, mostly from waiting: a 30-minute fix becomes a day with code review, a week with design review and a quarter when another team must schedule it. AI speeds up coding, not the queue, so cut reviews by building quality and trust.
- Give AI "why" context too: evergreen (principles, values, domain), future (quarter goals) and past (old goals, ADRs). Check first whether it is written down, findable and taken seriously by people.
- Doist hires for passion in functional teams that own a platform, then staffs temporary squads per quarter; this let it move almost the whole company onto one product in four weeks, but features can be orphaned when feedback arrives months later. Its product team is four people for about 30 product engineers, who dogfood daily.
- AI shifts engineering time from creating code to verifying it, a "middle loop" between writing code and CI/CD that needs deliberate skill-building.
- Writing is thinking: let LLMs help with research, checking and ideas, but write the final words yourself.
- Regular optional "AI aha" show-and-tells, where everyone including the manager shares one discovery or mistake, help close the gap between engineers who thrive with AI tools and those left behind.

## Links

- [How to Manage Context in AI Coding](https://refactoring.fm/p/managing-context-for-ai-coding) — Luca's guide arguing that context engineering, shared across the team and fetched dynamically by the AI, matters more than better prompts. (not read: paywall)
- [Doist](https://doist.com/) — The company behind Todoist and Twist whose CTO describes its team structure. (not read: fetch limit)
- [Twist](https://twist.com/) — Doist's async team messaging app, which most of the company pivoted to within four weeks during COVID. (not read: fetch limit)
- [How Todoist is built, with Gonçalo Silva](https://refactoring.fm/p/how-todoist-is-built-with-goncalo) — Podcast episode with Doist's CTO on running a bootstrapped, profitable, fully remote company of about 100 people serving over 50 million users: async work, functional teams with squads, product vision versus feedback, and AI. (not read: paywall)
- [Interview on Spotify](https://open.spotify.com/episode/3NCLKPNCEHKiqOTjPQi1rb) — Audio version of the Doist CTO interview. (not read: failed)
- [Interview on YouTube](https://www.youtube.com/watch?v=zaGmjQzmR-I) — Video version of the same interview. (not read: failed)

### Weekly readings

- [Every Layer of Review Makes You 10x Slower](https://apenwarr.ca/log/20260316) — Avery Pennarun shows how each approval layer multiplies wall-clock time about tenfold through waiting, and argues for small, trusting teams with quality built in rather than more review.
- [The Middle Loop](https://annievella.com/posts/the-middle-loop/) — Annie Vella describes engineers spending less time on most tasks and more on supervising AI output, a new middle loop that redefines the role and needs new skills.
- [Don't Let AI Write For You](https://alexhwoods.com/dont-let-ai-write-for-you/) — Alex Woods argues that drafting is how you think, and LLM-written prose erodes both your understanding and readers' trust; use LLMs for research and checking instead.
- [AI "Aha" Team Meetings](https://larahogan.me/blog/ai-aha-team-meetings/) — Lara Hogan proposes short, optional show-and-tells where each person, manager included, shares a recent AI discovery or mistake, with explicit attention to psychological safety.

## Worth learning next

- Writing ADRs and a short principles doc that coding agents can read as "why" context for a backend repo.
- Measuring review wait time versus work time in your own delivery pipeline.

## Source

- Issue on the web: https://refactoring.fm/p/why-context-functional-teams-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d61a3804ee08fc)
