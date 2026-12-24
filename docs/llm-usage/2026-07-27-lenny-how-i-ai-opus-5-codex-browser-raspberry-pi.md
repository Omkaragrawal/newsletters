---
title: "How I AI: Claude Opus 5 Review + Browser use in Codex + How Cursor and a Raspberry Pi makes AI fun"
source: "Lenny's Newsletter (How I AI)"
date: 2026-07-27
topic: llm-usage
tags: [computer-use, browser-automation, ai-testing, model-comparison, codex, cursor]
link: "https://www.lennysnewsletter.com/p/how-i-ai-claude-opus-5-review-browser"
gmail_thread: "19fa421014d667a8"
---

## Summary

A weekly round-up of three How I AI episodes. Claire Vo shows five real uses of computer and browser control in Codex (QA of her own app, persona-based user research, LinkedIn inbox triage, fixing her router via iPhone mirroring, and shopping). Maddie Reese explains how she went from no coding background to building a tweet pager, a receipt printer and a personal API with Cursor and a Raspberry Pi. Claire also reviews Claude Opus 5 after a seven-model blind benchmark and a personality test: it won on output quality but was the most frustrating to work with in chat.

## Key takeaways

- Agent-driven QA is more exhaustive than a founder's own testing: asked simply to "QA the onboarding flow", Codex tried team and individual paths and required-field edge cases and found a blocking bug that had lived for months because the author always filled the form correctly.
- Give frontier models the goal, not a 25-item checklist; open-ended tasks got broader coverage with fewer blind spots from the author's assumptions.
- Persona testing (use the product as "a PM just out of a meeting" or "an engineer picking up a PRD") surfaces structural UX friction that abstract AI critique misses.
- Match model and effort level to the job: LinkedIn triage worked fine at medium effort after starting at high effort, which matters when browser agents run all day.
- When a site shows a CAPTCHA or bot check, a short human hand-off (the person completes it, then returns control) is a practical split of work.
- Hardware hobby workflow: idea, ask the AI to interview you until the design is settled, then a shopping list, buy, build; reviewing the list caught wrong wire specs before purchase.
- Claude Opus 5 scored 78 overall in the blind benchmark (Sonnet 5 77, GPT-5.6 Sol 76, Gemini 3.1 Pro last at 32 by human score vs 66 by the LLM judge), but behaved timidly in chat (deferring trivial merge conflicts, asking for approval); Claire prefers it for asynchronous front-end and prototyping work.
- With frequent model releases, raw capability is becoming table stakes; speed, cost, personality and specific strengths increasingly decide which model to use.

## Links

### Computer and browser use in Codex
- [How I AI: 4 hands-free workflows using Codex browser automation](https://www.chatprd.ai/how-i-ai/4-hands-free-workflows-using-codex-browser-automation) — Episode write-up of Claire's browser and computer-use workflows in Codex. (not read: fetch limit)
- [Automate LinkedIn inbox triage with AI browser automation](https://www.chatprd.ai/how-i-ai/workflows/automate-linkedin-inbox-triage-with-ai-browser-automation) — Step-by-step workflow for having an agent read unread messages, draft replies and flag ones needing a personal answer. (not read: fetch limit)
- [Conduct AI-powered user research by impersonating personas](https://www.chatprd.ai/how-i-ai/workflows/conduct-ai-powered-user-research-by-impersonating-personas) — Workflow for having a browser agent use a product as a specific persona to expose friction. (not read: fetch limit)
- [Automate web app QA testing with AI browser automation](https://www.chatprd.ai/how-i-ai/workflows/automate-web-app-qa-testing-with-ai-browser-automation) — Workflow for open-ended agent QA passes over an app's flows. (not read: fetch limit)

### Cursor and a Raspberry Pi
- [Building a pager, printer and personal API with AI](https://www.chatprd.ai/how-i-ai/building-a-pager-printer-and-personal-api-with-ai) — Episode write-up of Maddie Reese's hardware projects built with Cursor. (not read: fetch limit)
- [How to build a physical inbox with a Raspberry Pi](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-physical-inbox-with-a-raspberry-pi) — Workflow for the AI-powered thermal receipt printer project. (not read: fetch limit)
- [How to get Twitter/X notifications on a retro '90s pager](https://www.chatprd.ai/how-i-ai/workflows/how-to-get-twitter-x-notifications-on-a-retro-90s-pager) — Workflow for routing tweets through several services to a pager. (not read: fetch limit)

### Claude Opus 5 review
- [My surprising verdict on Claude Opus 5](https://www.chatprd.ai/how-i-ai/my-surprising-verdict-on-claude-opus-5) — Episode write-up of the personality test and seven-model benchmark. (not read: fetch limit)
- [Generate high-quality front-end prototypes with Claude Opus 5](https://www.chatprd.ai/how-i-ai/workflows/generate-high-quality-front-end-prototypes-with-claude-opus-5) — Recommends giving Opus 5 a detailed prompt for a full React/Tailwind first draft, then iterating with blunt, direct feedback to strip its verbose commentary and fix functional and styling errors.
- [How to conduct an AI personality test to compare LLM behaviours](https://www.chatprd.ai/how-i-ai/workflows/how-to-conduct-an-ai-personality-test-to-compare-llm-behaviors) — Workflow for comparing models with short probing questions instead of benchmarks. (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used here for browser and computer control. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor used for ideation and building hardware projects. · area: ai-llm
- [Raspberry Pi](https://www.raspberrypi.com/) — Single-board computer behind the pager, printer and personal API projects. · area: devops-infra
- [ChatPRD](https://www.chatprd.ai/) — Claire Vo's AI product-docs tool, the app being QA'd and persona-tested. · area: ai-llm

## Worth learning next

- Using browser agents (Playwright-driven or computer-use) for exploratory QA of your own Node.js web apps.
- Picking model and reasoning-effort levels by task to control agent cost.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-claude-opus-5-review-browser
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa421014d667a8)
