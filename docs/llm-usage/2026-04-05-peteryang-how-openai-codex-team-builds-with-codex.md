---
title: "How OpenAI's Codex Team Builds with Codex (43 Min) | Alex & Romain"
source: "Peter Yang (Behind the Craft)"
date: 2026-04-05
topic: llm-usage
tags: [codex, openai, multi-agent, ai-native-teams, podcast]
link: "https://creatoreconomy.so/p/how-openai-codex-team-builds-with-codex-alex-romain"
gmail_thread: "19d5dc745fc48e34"
---

## Summary

Peter Yang talks with Codex product lead Alexander Embiricos and developer-experience lead Romain Huet about how the OpenAI Codex team builds Codex with Codex. The episode opens with a live demo of building a game in seconds with Codex Spark, then covers ten-bullet specs, designers who now write more code than engineers did six months earlier, planning only near-term and long-term, how the product lead spends his day, why the traditional career ladder no longer fits, and what the team looks for in hires instead of resumes. Only the first two of Peter's ten written takeaways are outside the paywall.

## Key takeaways

- Plan concrete milestones up to about 8 weeks out plus a long-term view of where models are heading, and skip 6-12 month roadmaps: AI coding moves too fast for medium-term plans to stay true.
- Specs can shrink to about ten bullets when building is cheap; the prototype becomes the spec.
- The Codex app was designed around delegating to several agents at once because juggling many terminals was the wrong UX; the team prototyped app shapes early before settling on a simple agent-management view.
- With coding agents, designers on the team write substantial production code, which blurs role boundaries and the classic career ladder.
- Hiring signal on this team is what people have built and shipped, not their resume.

## Links

- [Episode on YouTube](https://www.youtube.com/watch?v=9qXc-THAvc0) — The full 43-minute conversation, with chapters for the Codex Spark demo, specs, planning horizons, the PM's day, career ladders and hiring. (not read: failed)
- [Alexander Embiricos on X](https://x.com/embirico) — Codex product lead and guest. (not read: failed)
- [Romain Huet on X](https://x.com/romainhuet) — Head of developer experience at OpenAI and guest. (not read: failed)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent (CLI and app) built for delegating work to several agents in parallel; Codex Spark is the fast variant shown in the demo · area: ai-llm

## Worth learning next

- Running several coding agents in parallel on one backend repo (worktrees, task isolation, review flow).
- Writing short, testable specs that an agent can execute against.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-openai-codex-team-builds-with-codex-alex-romain
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d5dc745fc48e34)
