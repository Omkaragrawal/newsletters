---
title: "How to Thrive as an EM in the AI Era"
source: "Engineering Leadership"
date: 2026-05-03
topic: engineering-career
tags: [engineering-management, product-mindset, ai-adoption, team-autonomy, claude-code]
link: "https://newsletter.eng-leadership.com/p/how-to-thrive-as-an-em-in-the-ai"
gmail_thread: "19deedf22b599632"
---

## Summary

A case study from Gregor Ojstersek's upcoming book "The Multiplier Mindset", written by guest author Anton Zaides, an engineering manager at HoneyBook who leads seven engineers and was previously director of engineering at an agri-tech drone startup. Anton splits an EM's job into five areas (product building, team support, customer support, technical direction and the team's future) and argues you pick which to focus on by what the team lacks, not by what you enjoy. He explains how he became product-minded through customer visits, business metrics like gross margin and extreme dogfooding, how he builds a team that doesn't route everything through him, and how he nudges AI adoption without mandates. He closes with how he runs a 10-person greenfield project out of a shared context repo in Claude Code.

## Key takeaways

- Focus your EM time on what the team lacks right now: with a strong senior team on an unfamiliar stack (Rails), Anton skipped technical direction and spent his time on long-neglected 1:1s and the support-ticket backlog no one owned.
- Tie engineering work to business numbers: a small route-planning feature let drone pilots fly about 11% more, which moved gross margin (under 50% against a 60% goal); framing stability work as "fewer support hires" got it prioritised.
- An engineer-built LLM "hotfixer" that scans recent commits and tickets when a support ticket opens, suggests a likely cause and surfaces similar past tickets made recurring issues visible; fixing root causes cut production load by 30-40%.
- Cheap code raises the cost of wrong decisions: when implementation is easy you ship bad ideas faster, so managers need more involvement in what gets built and more disciplined planning, not less.
- Make every project owned by an engineer and rotate a team representative for day-to-day requests, so knowledge and decisions don't bottleneck on the manager.
- A project context repo (meeting transcripts, Slack summaries, topic markdown synced to Notion) queried through Claude Code replaced many status conversations on a multi-team project.
- Ways to reach customers as an engineer: sit silently in PM, sales or support calls; contact a user whose ticket you fixed; ask customer success to introduce a power user.

## Links

- [The Multiplier Mindset (O'Reilly early release)](https://www.oreilly.com/library/view/the-multiplier-mindset/0642572310509/) — Gregor Ojstersek's book on moving from senior engineer to tech leader in the AI era, with eight case studies of tech leads, EMs, staff engineers and architects. (not read: fetch limit)
- [Manager.dev newsletter](https://newsletter.manager.dev/newsletter) — Anton Zaides' weekly newsletter with practical ideas for engineering managers. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Terminal coding agent Anton works in about 90% of the time, including for querying the project context repo. · area: ai-llm
- [Notion](https://www.notion.com) — Workspace the project's topic markdown files sync into. · area: utilities

## Worth learning next

- Building an LLM support-ticket triage step that searches recent commits and resolved tickets (embeddings over ticket history plus git log) for a Node.js backend team.
- Translating backend reliability work into business metrics (support cost, margin, retention) when pitching it to leadership.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-thrive-as-an-em-in-the-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19deedf22b599632)
