---
title: "How I AI: Codex Goals explained & Claude Opus 4.8 review & Building an iPhone app with zero technical skills"
source: "Lenny's Newsletter (How I AI)"
date: 2026-06-01
topic: llm-usage
tags: [codex, claude, long-running-agents, model-review, vibe-coding, podcast]
link: "https://www.lennysnewsletter.com/p/how-i-ai-codex-goals-explained-and"
gmail_thread: "19e83bdc44108e49"
---

## Summary

Weekly roundup of three How I AI episodes. Claire Vo explains Codex's `/goal` feature, which lets an agent work for hours toward a defined outcome, with examples clearing Sentry errors, cleaning 3,900 emails and organising Linear tasks, plus a six-part template for writing goals. She also reviews Claude Opus 4.8 across coding, design and strategy, praising its voice and greenfield prototyping but flagging hallucinations when stuck and weaker work in existing codebases and on numbers-heavy strategy versus Opus 4.7. The third episode follows a recruiter with no coding background who shipped an iPhone fitness app using Replit, Claude, Claude Code, Gemini, Higgsfield and Kling.

## Key takeaways

- A goal is not a prompt: a prompt says what to do, a goal describes what a good outcome looks like and how to check it ("reduce P95 checkout latency below X while keeping the correctness suite green"), so the agent can loop work, verify, continue.
- Six parts of a strong goal: outcome, verification, constraints (what must not regress), boundaries (tools and files), iteration policy (how to pick the next attempt), and stopping conditions (when to ask for help).
- Long runs are real but not cheap: one goal ran 5 h 45 min; the inbox cleanup used about 6 million tokens over four hours.
- Fix errors systematically: give the agent every Sentry trace, have it categorise, fix, then replay all historical examples until none fail, which yields a framework rather than scattered patches.
- Opus 4.8 review: strong writing and tool use, good for one-shot greenfield features; but it invented explanations when stuck (claiming checks it had not done), struggled to rebase and fix conflicts in a production codebase, and lost to 4.7 on data-anchored strategy, so verify wherever it sounds confident.
- Non-technical builder workflow: chat Claude as architect, Claude Code as engineer, the terminal as executor; when stuck, restart the prompt rather than edit it, or send screenshots and drawings.

## Links

- [How I AI: Bryce Rattner Keithley's no-code playbook for a fitness app](https://www.chatprd.ai/how-i-ai/bryce-rattner-keithleys-no-code-ios-fitness-app-with-replit-gemini-and-claude) — Written walkthrough of the episode's Replit, Gemini and Claude workflow. (not read: fetch limit)
- [Navigate the App Store submission process with Claude as a technical co-pilot](https://www.chatprd.ai/how-i-ai/workflows/navigate-the-app-store-submission-process-with-claude-as-a-technical-co-pilot) — Step-by-step workflow for getting an app through Apple review with Claude's help. (not read: fetch limit)
- [Create custom AI-generated animated workout videos with Gemini and Higgsfield](https://www.chatprd.ai/how-i-ai/workflows/create-custom-ai-generated-animated-workout-videos-with-gemini-and-higgsfield) — How the animal exercise videos were generated. (not read: fetch limit)
- [Build an MVP app with Replit using no-code vibe coding](https://www.chatprd.ai/how-i-ai/workflows/build-a-minimum-viable-product-app-with-replit-using-no-code-vibe-coding) — The first prototype step in Replit. (not read: fetch limit)
- [My first impressions of Claude Opus 4.8](https://www.chatprd.ai/how-i-ai/claude-opus-4-8-review) — Claire's written review covering coding, design and strategy tests. (not read: fetch limit)
- [Use Claude Opus 4.8's creativity to generate a playable game](https://www.chatprd.ai/how-i-ai/workflows/use-claude-opus-4-8-s-creativity-to-generate-a-playable-game) — The "impress a 9-year-old" agentic coding test. (not read: fetch limit)
- [Generate a data-driven business strategy with Claude Opus 4.7](https://www.chatprd.ai/how-i-ai/workflows/generate-a-data-driven-business-strategy-with-claude-opus-4-7) — The strategy prompt where 4.7 beat 4.8. (not read: fetch limit)
- [Build a greenfield prototype with a single prompt using Claude Opus 4.8](https://www.chatprd.ai/how-i-ai/workflows/build-a-greenfield-prototype-with-a-single-prompt-using-claude-opus-4-8) — One-prompt prototype workflow where 4.8 did well. (not read: fetch limit)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent; `/goal` runs long autonomous loops toward a verifiable outcome. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Gains dynamic workflows with parallel sub-agents alongside Opus 4.8. · area: ai-llm
- [Replit](https://replit.com) — Browser IDE and app builder used for the no-code MVP. · area: ai-llm
- [Sentry](https://github.com/getsentry/sentry) — Error tracking whose traces fed the error-elimination goal. · area: observability

## Worth learning next

- Write one goal with all six parts for a real backlog item (for example, clearing a class of production errors) and watch where the agent needs help.
- Before adopting a new model for production code, run your own rebase and edge-case tests instead of trusting launch benchmarks.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-codex-goals-explained-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e83bdc44108e49)
