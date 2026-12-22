---
title: "How Anthropic Builds And How Engineering Will Change Soon | Thariq Shihipar"
source: "The Peterman Pod"
date: 2026-09-07
topic: llm-usage
tags: [coding-agents, claude-code, agent-harness, verification, ai-adoption]
link: "https://www.developing.dev/p/how-anthropic-builds-and-how-engineering"
gmail_thread: "1a07c04b1510965e"
---

## Summary

Ryan Peterman interviews Thariq Shihipar from Anthropic's Claude Code team about how engineers there use the models day to day. Topics include onboarding with Claude as a thought partner, why the harness grows more complex as models improve, "loop engineering" (systems that prompt the model on a schedule), prompting tips, how code maintenance changes when most code is generated, and how they try to prevent breakages at higher code velocity. The email carries the full transcript.

## Key takeaways

- Give the model explicit permission to spend compute on hard problems ("this is hard, use subagents or workflows if you need them"); by default models optimize for a fast, roughly complete answer, and asking it to brainstorm first changes its behaviour.
- The harness matters more as models get better: hours-long runs need things like an auto-mode permission classifier, sandboxing and artifacts that summarize eight hours of work.
- "Loop engineering" means building a system that prompts the agent (daily triage, implementing feedback) instead of prompting it yourself; it only works with good skills, good data sources and solid verification.
- Fully autonomous changes depend on spec quality: a well-written ticket can be done end to end, but deciding whether an issue is worth fixing and what the product vision is stays human work.
- Revisit what code-maintenance rules still matter: naming and style matter less, while a verification harness and a "simplify after it works" step matter more (simplifying before the approach is proven wastes tokens).
- To reduce incidents at high velocity, invest in the "dream" test and deploy environment: replay requests against mock databases and fixtures, and chaos-test everything.
- Onboarding buddies remain useful for social and cultural context; technical onboarding can mostly be done with the model.
- Much knowledge work reduces to code: accounting with Python scripts instead of spreadsheets, video editing with FFmpeg.

## Links

- [How Anthropic Builds And How Engineering Will Change Soon](https://www.developing.dev/p/how-anthropic-builds-and-how-engineering) — The episode page with full transcript and timestamps; links to YouTube, Spotify and Apple Podcasts and to the guest's profile are tracking redirects only (not read: from issue text).

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; discussed features include auto mode, skills (a "simplify" skill), scheduled loops and `/goal` for overnight runs · area: ai-llm
- [FFmpeg](https://ffmpeg.org) — Media toolkit the guest drives from Claude Code for video editing · area: utilities
- [Figma MCP server](https://www.figma.com) — Lets Claude Code read design files and turn them into React components · area: ai-llm

## Worth learning next

- Build a verification harness (tests, request replay, recordings) before handing larger tasks to coding agents.
- Set up a scheduled agent loop (for example, issue triage) with clear skills and checks.

## Source

- Issue on the web: https://www.developing.dev/p/how-anthropic-builds-and-how-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07c04b1510965e)
