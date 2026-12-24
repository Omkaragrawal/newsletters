---
title: "Cat RPG dungeon masters, sub-agent myths, a robot with personality, and more!"
source: "DEV Community Digest"
date: 2026-06-24
topic: llm-usage
tags: [ai-agents, sub-agents, agent-harness, legacy-code, ai-workflows]
link: ""
gmail_thread: "19ef6bdb50c953cc"
---

## Summary

DEV's weekly community newsletter: winners of the Gemma 4 and Hermes Agent challenges, two community discussions,
and the editors' top 7 posts. This week's picks lean heavily on AI agents (reliability patterns taught through a
game, designing harnesses, whether you need sub-agents, premortems with coding agents) plus a robot-personality
build, Satya Nadella's warning on outsourcing know-how to AI, and legacy migrations.

## Key takeaways

- Before splitting work across sub-agents, treat it as a coordination problem: the "You don't need sub-agents" post argues the classic 1975 lesson (adding workers adds communication overhead) applies to agent orchestration too.
- Premortems work well with coding agents: ask Claude or Codex to assume a plan has already failed and explain why, which surfaces sharper risks than asking "is this plan good?".
- Agent reliability patterns stick better when built into a working demo, as one AWS Builder did with a cyberpunk cat RPG.
- For legacy systems, delay makes things worse; weigh a big-bang rewrite against a strangler-pattern migration early.
- Nadella's "token capital" framing: handing core workflows to outside models risks losing a company's know-how and identity.

## Links

### Community

- [Congrats to the Gemma 4 Challenge winners](https://dev.to/devteam/congrats-to-the-gemma-4-challenge-winners-4fgc) — Winning projects built with Google's Gemma 4 models. (not read: fetch limit)
- [Congrats to the Hermes Agent Challenge winners](https://dev.to/devteam/congrats-to-the-hermes-agent-challenge-winners-3on0) — Winning projects from the Hermes agent challenge. (not read: fetch limit)
- [Share your favourite AI buzzwords and key terms](https://dev.to/jess/working-on-a-silly-project-share-your-favorite-ai-buzzwordsphrases-and-general-key-terms-with-me-664) — Discussion collecting AI jargon for a fun project. (not read: fetch limit)
- [Dev Opportunity Radar #4: Anthropic Fellows, $30K for Founders, and AWS She Builds](https://dev.to/devengers/dev-opportunity-radar-4-anthropic-fellows-30k-for-founders-and-aws-she-builds-2a6b) — Roundup of fellowships, grants and programmes for developers. (not read: fetch limit)

### Top 7 posts

- [I built a cyberpunk cat RPG to teach production AI architecture](https://dev.to/aws-builders/i-built-a-cyberpunk-cat-rpg-to-teach-production-ai-architecture-3a2b) — Makes agent reliability patterns concrete by building them into a playable demo. (not read: fetch limit)
- [AI isn't something to trust, it's something to design (series final)](https://dev.to/ryantsuji/ai-isnt-something-to-trust-its-something-to-design-series-final-30aa) — A developer's lessons designing AI harnesses, including the trial and error. (not read: fetch limit)
- [Coding a robot's personality: HRI with the Open Duck Mini and Gemini Live](https://dev.to/googleai/coding-a-robots-personality-hri-with-the-open-duck-mini-animations-vibe-coding-and-gemini-live-1hh9) — Giving a small robot personality with custom animation tooling, vibe coding and the Gemini Live API. (not read: fetch limit)
- [You don't need sub-agents](https://dev.to/tony__vi/you-dont-need-sub-agents-1eh7) — Re-examines multi-agent orchestration as a 1975-era coordination problem. (not read: fetch limit)
- [The risk of losing your know-how and identity: Satya Nadella's warning on AI](https://dev.to/leolanese/the-risk-of-losing-your-know-how-and-identity-microsoft-satya-nadellas-warning-on-ai-eel) — Unpacks Nadella's "token capital" idea and the stakes of outsourcing workflows to external models. (not read: fetch limit)
- [How I use premortems with Claude and Codex](https://dev.to/pablonax/how-i-use-premortems-with-claude-and-codex-46mm) — Getting better agent feedback by having it assume the plan failed. (not read: fetch limit)
- [Who here has worked with legacy? The longer you wait, the worse it gets](https://dev.to/sylwia-lask/who-here-has-worked-with-legacy-the-longer-you-wait-the-worse-it-gets-58bk) — Choosing between a big-bang rewrite and a strangler-pattern migration. (not read: fetch limit)
- [Top 7 featured DEV posts of the week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-55d8) — The full roundup post. (not read: fetch limit)

## Packages and tools

- [Gemini Live API](https://ai.google.dev/gemini-api/docs/live) — Real-time voice/video API used to give a robot conversational personality. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used for premortem-style plan reviews. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI coding agent, also used for premortems. · area: ai-llm

## Worth learning next

- When single-agent with good context beats multi-agent orchestration.
- Strangler-fig migrations for legacy Node.js services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef6bdb50c953cc)
