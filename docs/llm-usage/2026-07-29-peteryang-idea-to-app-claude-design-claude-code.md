---
title: "Full Tutorial: From Idea to App with Claude Design and Claude Code in 25 Minutes"
source: "Peter Yang (Behind the Craft)"
date: 2026-07-29
topic: llm-usage
tags: [claude-code, ai-prototyping, design-systems, specs, agent-skills, ai-design-tools]
link: "https://creatoreconomy.so/p/full-tutorial-from-idea-to-app-with"
gmail_thread: "19fae36bc72783c2"
---

## Summary

Peter Yang shows his six-step process for designing and building Tastemaker, a personal page for sharing favourite movies, TV shows and games, using Claude Code and Claude Design. The steps are: define the user problem, gather inspiration and write a design.md, prototype key screens in Claude Design, write an interactive HTML spec covering product, design and tech, design core flows, default states and edge cases, then build with Claude Code. His recap is that planning should take at least half the time. The free email covers the first three steps in detail; the rest is in the 25-minute video and the paid part, along with his /spec skill.

## Key takeaways

- Write a design.md (colours, typography, spacing, tone) before prototyping; without one, AI-generated UIs drift towards the same recognisable default look.
- Seed the design.md from screenshots of an app whose visual direction you like, then tell the model the principle you want (for example "keep the interface quiet and let the cover art carry the colour").
- Start with a problem-definition prompt that asks the agent to find evidence the problem exists online; for a real product you would still talk to users.
- A single HTML spec that holds product, design and tech requirements gives the coding agent one source of truth for flows, default states and edge cases.
- Prototyping does not need the most expensive model; he found Opus good enough in Claude Design to save tokens.
- Spend at least half the project time on planning and specs before handing the build to the agent.

## Links

- [no-ai-slop skill](https://github.com/petergyang/no-ai-slop) — Peter's open-source skill that strips 20+ common AI writing patterns from text; the issue says it passed 3.1K GitHub stars. (not read: fetch limit)
- [Use my no-ai-slop skill](https://creatoreconomy.so/p/use-my-no-ai-slop-skill-to-remove-20-ai-slop-patterns) — His earlier post introducing that skill; found by search. (not read: fetch limit)

## Packages and tools

- [Claude Design](https://claude.ai/) — Anthropic's AI-native design tool used here to prototype screens from a design.md. · area: ai-llm
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's coding agent, used for problem research and the final build. · area: ai-llm
- [no-ai-slop](https://github.com/petergyang/no-ai-slop) — Agent skill that removes AI writing patterns. · area: ai-llm
- [Mobbin](https://mobbin.com/) — Library of real app screenshots for design inspiration. · area: frontend-ui
- [designmd.sh](https://designmd.sh/) — Collection of design.md files for popular products. · area: frontend-ui
- [Replit](https://replit.com/) — Sponsor; Claude Design can send a design straight to Replit to build. · area: devops-infra

## Worth learning next

- Writing reusable spec templates (product, design, tech) that coding agents follow reliably.
- Building your own agent skills (SKILL.md) for repeated steps like problem definition and spec writing.

## Source

- Issue on the web: https://creatoreconomy.so/p/full-tutorial-from-idea-to-app-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fae36bc72783c2)
