---
title: "When to Use Fable 5.2 vs Opus 5.5 in Claude Code (Full Tutorial)"
source: "Peter Yang (Behind the Craft)"
date: 2026-11-11
topic: llm-usage
tags: [claude-code, model-selection, prompting, coding-agents]
link: "https://creatoreconomy.so/p/when-to-use-fable-vs-opus-in-claude-code-full-tutorial"
gmail_thread: "1a1cb731b6492c69"
---

## Summary

A practitioner's guide (sponsored by Anthropic) to choosing between Anthropic's two top models inside Claude Code. Fable 5.2 is stronger on most tasks including coding and long-running agents but costs about twice as much per token, so the recommendation is to use Opus 5.5 as the daily driver and save Fable for the hardest work. The free part includes usage tips from an Anthropic researcher; the per-use-case prompts are in the full post/video.

## Key takeaways

- Default to Opus 5.5 for routine work (email triage, workflow automation, personal apps); use Fable 5.2 for strategic, ambiguous or high-stakes tasks and for auditing your own skills/prompts for bugs.
- Fable costs ~2x per token; on the Max plan it can use up to half the weekly limit, so budget it deliberately.
- Ask the model what is wrong with your idea before it builds anything.
- Run Fable at medium effort, which is what Anthropic staff reportedly do.
- State up front what needs your approval and what the agent can do on its own.
- Hand it a whole project rather than one next step; the stronger model plans the steps itself.

## Links

- [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) — Anthropic's launch post for the two models, which the article condenses into a short TL;DR before comparing Fable with Opus. (not read: failed)
- [Turbo Tails](https://turbo-tails.vercel.app/) — A free browser 3D kart racing game the author built with Fable, offered as an example of what the model can produce. (not read: failed)
- [Video tutorial](https://www.youtube.com/watch?v=fAkm3YQg73s) — The full video version of the post, with chapters for each of the five use cases and the closing prompting tip. (not read: failed)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, where the author runs both models side by side · area: ai-llm
- [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) — Anthropic's strongest general model, about twice the per-token cost of Opus · area: ai-llm
- [Claude Opus 5.5](https://www.anthropic.com/claude/opus) — Anthropic's model recommended here as the everyday default · area: ai-llm
- [Claude Design](https://claude.ai/) — Anthropic tool the author uses to design and build a mobile app in one of the use cases · area: frontend-ui

## Worth learning next

- Designing Claude Code permission and approval boundaries for a backend repo.
- Cost-aware model routing: when a cheaper model plus a better harness beats a frontier model.

## Source

- Issue on the web: https://creatoreconomy.so/p/when-to-use-fable-vs-opus-in-claude-code-full-tutorial
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1cb731b6492c69)
