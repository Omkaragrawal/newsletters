---
title: "How I AI: How the engineer behind Claude Cowork actually uses Claude Cowork & What launched at Google I/O 2026"
source: "How I AI (Lenny's Newsletter)"
date: 2026-05-25
topic: llm-usage
tags: [claude-cowork, gemini, google-io, model-selection, ai-workflows]
link: "https://www.lennysnewsletter.com/p/how-i-ai-how-the-engineer-behind"
gmail_thread: "19e5fb355773c1f0"
---

## Summary

Two How I AI episodes with Claire Vo. In the first, Felix Rieseberg, engineering lead for Claude Cowork and Claude Code Desktop at Anthropic, shows his personal uses of Claude: a 3D floor planner built from a 2D house plan, email as a furniture inventory database, live auto-updating dashboards from connected apps, and a $20 hardware "Claude buddy". In the second, Claire tests the Google I/O 2026 launches live (Gemini 3.5 Flash, Antigravity 2.0, AI Studio with Workspace, Omni video, Flow, Stitch and Pomelli) and finds many announced features not yet working.

## Key takeaways

- Model choice heuristic from Felix: use Sonnet for well-scoped, specific tasks; use Opus when you need the model to work out what you actually want rather than what you literally said.
- "Go one abstraction layer up, then again": instead of typing furniture dimensions, ask Claude what furniture you own; then ask it to find that in your email receipts yourself.
- Your email archive is a ready-made structured database (purchases, confirmations, travel), so point the agent at it before building data entry.
- When the agent gets something wrong, debug the workflow: ask it to walk through where it diverged from what you expected, then fix the prompt, data source or add a dry run.
- Gemini 3.5 Flash is pitched as matching frontier coding models at about 4x the speed; Antigravity 2.0 adds projects, cron-scheduled tasks and subagents, reaching parity with Claude Code and Codex rather than leading.
- Google's launch-to-availability gap is the main problem: Workspace integration in AI Studio and avatar creation in Flow failed in testing, which erodes trust in the roadmap; Gemini's multimodal work (video to blog post, animating drawings) remains its strongest area.

## Links

### Felix Rieseberg episode

- [Felix Rieseberg's Claude workflows for 3D house design and a $20 hardware buddy](https://www.chatprd.ai/how-i-ai/felix-rieseberg-claude-code-cowork-workflows-for-3d-house-design-and-hardware-buddy) — ChatPRD's written recap of the episode and its workflows. (not read: fetch limit)
- [How to build a $20 physical AI "buddy" with Claude Code](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-20-physical-ai-buddy-with-claude-code) — Step-by-step workflow for wiring cheap hardware to Claude Code. (not read: fetch limit)
- [How to create an interactive 3D house model from a floor plan using AI](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-an-interactive-3d-house-model-from-a-floor-plan-using-ai) — Workflow for turning a 2D plan and email-sourced furniture into a 3D planner. (not read: fetch limit)
- [How to build a live, auto-updating personal dashboard with Claude](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-live-auto-updating-personal-dashboard-with-claude) — Workflow for a live artifact that refreshes from connected services. (not read: fetch limit)

### Google I/O 2026 recap

- [My live test of Google I/O's new AI tools, from Gemini 3.5 Flash to Omni video](https://www.chatprd.ai/how-i-ai/google-io-new-ai-tools-gemini-35-flash-to-omni-video) — Claire's written notes on what worked and what didn't in each launch. (not read: fetch limit)

## Packages and tools

- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's desktop agent for knowledge work; live artifacts refresh from connected apps. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, used for the hardware buddy build. · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic IDE; 2.0 adds projects, cron-scheduled tasks, subagents and a `/grill-me` requirements command. · area: ai-llm
- [Google AI Studio](https://aistudio.google.com/) — Google's no-code app builder and model playground, now promising Workspace integration. · area: ai-llm

## Worth learning next

- Try the Sonnet-versus-Opus heuristic on your own tasks: note which prompts were well-scoped and which needed interpretation.
- Build one small "live" dashboard over your own data sources (calendar, mail, GitHub) to learn how connectors and refresh work.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-how-the-engineer-behind
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5fb355773c1f0)
