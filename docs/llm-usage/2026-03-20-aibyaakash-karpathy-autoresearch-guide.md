---
title: "The Guide to Andrej Karpathy's Autoresearch"
source: "AI by Aakash (Aakash Gupta)"
date: 2026-03-20
topic: llm-usage
tags: [ai-evals, prompt-optimization, claude-code, agent-skills, ai-news]
link: "https://www.aibyaakash.com/p/autoresearch-guide"
gmail_thread: "19d097bc6a3abb7e"
---

## Summary

The main piece is a guide to using Andrej Karpathy's autoresearch loop beyond ML: a coding agent edits one file, scores the result with a fixed evaluation it may not touch, commits the change with git if the score rose and resets it if not, then repeats, about 12 rounds an hour. Aakash sets out the three conditions the loop needs, a three-step setup in Claude Code, six use cases (skills, cold email, ad copy, video scripts, onboarding emails, job posts) and three common mistakes. Before that comes a news round-up: Google's Ask Maps and Immersive Navigation, Travis Kalanick's robotics company Atoms, Anthropic's Dispatch for Cowork, an open-source AERIS-10 radar, Claude's in-chat visuals, Codex subagents, Google Stitch, Claude Code Remote Control and Cursor's raise. It closes with takeaways from a Marc Andreessen interview.

## Key takeaways

- The loop works only when three things hold: the output can be scored with a number, scoring runs with no human, and only one file changes per round; the agent must never be able to edit the eval, or it will make the test easier.
- Score with 3 to 6 binary yes/no questions over about 30 generated outputs per round; fewer invites loopholes, more makes the agent game the checklist, and 1-7 rating scales produce mediocre "4s".
- Lock the eval when round one starts; if it is wrong, stop, fix it and restart, because changing it mid-run makes earlier rounds incomparable (Karpathy keeps `prepare.py` read-only for this reason).
- Reported results: Karpathy found 20 stacked improvements (11% faster) in code he had already hand-tuned; Shopify's Liquid template engine got 53% faster rendering from 93 automated commits; a landing-page copy skill went from 41% to 92% in four rounds, with one regression reverted automatically.
- One round costs about 5 minutes and a night of about 100 rounds costs roughly $25 in compute; any agent that can read and edit files and use git can run it.

## Links

### Top news and other news

- [How we're reimagining Maps with Gemini (Google)](https://blog.google/products-and-platforms/products/maps/ask-maps-immersive-navigation/) — Google's announcement of Ask Maps, a Gemini chat layer over 300M+ places and 500M reviews, and Immersive Navigation, a 3D driving view built from Street View and aerial imagery. (not read: fetch limit)
- Travis Kalanick renames his ghost-kitchen company Atoms and reveals a robotics business across food, mining and transport. (not read: link not resolved)
- A Sydney entrepreneur used ChatGPT and AlphaFold to design a personalised mRNA cancer vaccine for his dog; the tumour reportedly shrank 75%. (not read: link not resolved)
- [Dispatch in Claude Cowork (Anthropic tutorial)](https://claude.com/resources/tutorials/dispatch-in-claude-cowork) — Pair a phone with Claude Desktop and send Cowork tasks from anywhere, returning to finished work. (not read: fetch limit)
- [Open-source radar 95% cheaper than commercial systems (Tom's Hardware)](https://www.tomshardware.com/maker-stem/open-source-radar-system-is-95-percent-cheaper-than-usd250-000-commercial-offerings-has-20-kilometer-range-moroccan-engineer-designs-aeris-10-radar-shares-it-on-github) — A Moroccan engineer's AERIS-10 phased-array radar with beam steering and 20 km multi-target tracking for about $5,000-$15,000 in parts. (not read: fetch limit)

### Resources and tools

- [Claude now creates interactive charts, diagrams and visualizations](https://claude.com/blog/claude-builds-visuals) — Anthropic's post on Claude drawing interactive visuals inline in the conversation. (not read: fetch limit)
- Self-improving Claude skills and Codex subagent support — The author's pointers to making SKILL.md skills learn from their outputs and splitting work across parallel subagents. (not read: link not resolved)
- Google Stitch update — Free tier of 350 generations a month after Google bought Galileo AI, with DESIGN.md export for coding agents. (not read: link not resolved)
- [Claude Code Remote Control (docs)](https://code.claude.com/docs/en/remote-control) — Start a session in the terminal and continue controlling it from the Claude app or the web while it runs on your machine. (not read: fetch limit)
- Cursor raising at a $50B valuation while xAI hires two of its product leaders. (not read: link not resolved)

### The autoresearch guide

- [karpathy/autoresearch (GitHub)](https://github.com/karpathy/autoresearch) — Karpathy's repo with the three-file convention (`program.md` instructions, an editable target and a read-only eval). (not read: fetch limit)
- [The "Karpathy Loop" (Fortune)](https://fortune.com/2026/03/17/andrej-karpathy-loop-autonomous-ai-agents-future/) — Fortune's piece naming the pattern and reporting the 20 improvements Karpathy's agent found. (not read: fetch limit)
- [Shopify's Liquid 53% faster (Simon Willison)](https://simonwillison.net/2026/Mar/13/liquid/) — Notes on Tobi Lütke running an autoresearch-style loop on Liquid for 93 commits and a 53% render speed-up. (not read: fetch limit)
- Eric Siu's (Single Grain) cold-email and ad-copy framework, MindStudio's write-ups of reply rates moving from 2-4% to 8-12%, and the Hyperspace network's 35 agents running 333 overnight experiments. (not read: link not resolved)
- Extended autoresearch guide for PMs on Product Growth, with six more use cases and an experiment-log strategy. (not read: link not resolved)
- David Senra's interview with Marc Andreessen — Takeaways: founders spend little time on introspection, founders beat professional managers in fast change, every new technology meets a moral panic, and Musk works the weekly bottleneck directly with frontline engineers. (not read: link not resolved)

## Packages and tools

- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's agent loop that edits, scores against a locked eval and keeps or reverts with git · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/remote-control) — Coding agent used to run the loop; now has Remote Control · area: ai-llm
- [Liquid](https://github.com/Shopify/liquid) — Shopify's templating engine, sped up 53% by the loop · area: frontend-ui

## Worth learning next

- Run an autoresearch loop on one prompt in a backend service (for example a transaction-categorisation prompt) with 3 to 5 binary checks and a locked eval script.
- Apply the same keep-or-revert loop to a performance target: one function, one benchmark number, git reset on regressions.

## Source

- Issue on the web: https://www.aibyaakash.com/p/autoresearch-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d097bc6a3abb7e)
