---
title: "Slave software, polarities, and weekly readings"
source: "Refactoring"
date: 2026-03-23
topic: engineering-career
tags: [personal-agents, automation, leadership, prioritization, open-source]
link: "https://refactoring.fm/p/slave-software-polarities-and-weekly"
gmail_thread: "19d19ba17410234e"
---

## Summary

The 200th Monday Ideas edition switches to a new format: one idea from a recent article, one from a podcast, and a short digest of the week's best reads. The article idea is that agents willing to do boring, repetitive work all day remove the case for a lot of glue software (Zapier and n8n automations, small internal tools): telling an agent "every hour, copy this from here to there" is far cheaper than building it, and agents cope with ambiguity that code can't. The podcast idea, from coach Richard Hughes-Jones, is "polarity work": many leadership either/or choices are really both/and. The readings cover the Thoughtworks future-of-software retreat, antirez on AI reimplementations of software, and Boz on relative prioritisation.

## Key takeaways

- A growing class of chores won't get software written for them at all: an agent instruction beats building deterministic automation when the task is ambiguous or one-off, even if code would be more efficient per run. The example: an agent exported a ~10,000-note Notion workspace to markdown, writing API scripts and improvising the tricky parts.
- Treat "empowerment vs directness" and "team needs vs business needs" as polarities to hold together, not choices; seeing them as opposites is usually a limiting belief.
- Prioritise relatively: ask whether an idea beats what you are doing now, not whether it is good in isolation. It makes trade-offs explicit and stops people hearing "your idea is bad".
- The bottleneck in AI-era software has moved from writing code to decisions, dependencies and market absorption; cognitive debt and audit ledgers of agent actions came up repeatedly at the retreat.
- Reimplementing behaviour without copying code is the GNU tradition; AI makes it cheap, so lasting value shifts to design, novelty and craft.

## Links

- [My experience with OpenClaw](https://refactoring.fm/p/my-experience-with-openclaw) — The author's two weeks with the open-source OpenClaw assistant as an executive assistant (morning briefs, meeting prep, notes, one-off tasks); the deeper sections are paywalled.
- [Leading beyond the framework, with Richard Hughes-Jones](https://refactoring.fm/p/leading-beyond-the-framework-with) — Podcast interview with a tech coach of 20+ years, source of the polarity-work idea. (not read: fetch limit)
- [Podcast episode on YouTube](https://www.youtube.com/watch?v=AtIm6kjqqjI) — Video version of the same interview. (not read: failed)
- [Finding Comfort in the Uncertainty (Annie Vella)](https://annievella.com/posts/finding-comfort-in-the-uncertainty/) — Report from the ~40-person retreat with eight themes: the bottleneck has moved, is code still the artifact, trust and cognitive debt, platforms as enablers, no settled mental model for agents, AI amplifies organisational strengths and weaknesses, the engineer's role shifting to supervising AI, and verifiable audit ledgers of agent actions.
- [The Future of Software Development retreat (Thoughtworks)](https://www.thoughtworks.com/about-us/events/the-future-of-software-development) — Event page for the February 2026 Deer Valley retreat hosted with Martin Fowler on engineering rigour, supervising agents, security and enterprise adoption.
- [GNU and the AI Reimplementations (antirez)](https://antirez.com/news/162) — Argues AI rewrites continue the GNU/Linux tradition of reproducing behaviour rather than code; copyright covers expression, not ideas, but a rewrite should add something new.
- [chardet issue #327](https://github.com/chardet/chardet/issues/327) — The original chardet author objects to relicensing version 7 from LGPL to a permissive licence after an AI-assisted rewrite; the thread on whether that escapes the LGPL was locked.
- [How we rebuilt Next.js with AI in one week (Cloudflare, vinext)](https://blog.cloudflare.com/vinext/) — Cloudflare's experimental Vite-based Next.js alternative for Workers, built by one engineer with AI for about $1,100 in tokens; early numbers show up to 4x faster builds and 57% smaller bundles, no build-time pre-rendering yet.
- [Prioritize Relatively (Boz)](https://boz.com/articles/prioritize-relatively) — Judge work against the alternatives, not on its own merit, so trade-offs are explicit.
- [Hybrid Hacker](https://hybridhacker.email/) — The author's other newsletter whose digest style this edition borrows. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI assistant used here for a large Notion-to-markdown export. · area: ai-llm
- [n8n](https://n8n.io/) — Workflow automation tool, named as the kind of glue an agent can replace. · area: devops-infra
- [Zapier](https://zapier.com/) — No-code automation service, same point. · area: devops-infra
- [vinext](https://blog.cloudflare.com/vinext/) — Cloudflare's experimental Vite-based Next.js reimplementation for Workers. · area: web-frameworks
- [chardet](https://github.com/chardet/chardet) — Python character-encoding detector at the centre of an AI-rewrite relicensing dispute. · area: utilities

## Worth learning next

- Where an agent-run chore should become deterministic code: cost per run, auditability and failure handling.
- Open-source licensing basics (LGPL vs MIT/BSD) before reusing AI-rewritten dependencies.

## Source

- Issue on the web: https://refactoring.fm/p/slave-software-polarities-and-weekly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d19ba17410234e)
