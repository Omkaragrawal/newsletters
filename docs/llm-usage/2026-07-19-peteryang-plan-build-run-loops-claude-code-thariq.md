---
title: "How I Plan, Build, and Run Loops with Claude Code in 40 Minutes | Thariq Shihipar"
source: "Peter Yang (Behind the Craft)"
date: 2026-07-19
topic: llm-usage
tags: [claude-code, agent-loops, planning, prompting, sub-agents]
link: "https://creatoreconomy.so/p/how-i-plan-build-and-run-loops-with-claude-code-thariq-shihipar"
gmail_thread: "19f7abb3a7a744c8"
---

## Summary

A podcast episode with Thariq Shihipar from the Claude Code team on getting longer, more ambitious work out of Claude: using /goal with a verifiable end state, planning with Claude to remove unknowns before building, using HTML artifacts for plans, running parallel Claude tasks from Slack, separating creator and verifier sub-agents, and why the team cut Claude Code's system prompt by 80%. The email gives the first three of ten takeaways; the rest is for paid subscribers.

## Key takeaways

- When a stronger model ships, first try removing instructions: the Claude Code team cut its system prompt by 80% because hard rules and examples were holding newer models back. Audit your CLAUDE.md and skills for deterministic instructions after each model upgrade.
- Plan with Claude to surface unknowns before building (for example, ask how a transcription tool like Whisper could fail), and read the plan yourself instead of trusting it blindly.
- Use /goal only when there is a verifiable finish line, such as a rendered video file or passing tests; "/goal build me a great game" produced poor results.
- Split work between a creator sub-agent and a separate verifier sub-agent so the checker isn't grading its own work.
- Parallel agent tasks can be driven from Slack, with the human staying focused on review while Claude works.

## Links

- Episode links (YouTube, Apple, Spotify, chapter timestamps and the /goal docs) are tracking redirects and were not resolved. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent; /goal keeps it working until a stated end condition is met. · area: ai-llm
- [Whisper](https://github.com/openai/whisper) — Speech-to-text model used in the one-shot video workflow. · area: ai-llm

## Worth learning next

- Prune your CLAUDE.md after the next model upgrade and compare results on a few repeated tasks.
- Set up a creator/verifier pair of sub-agents with tests as the verifier's finish line.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-i-plan-build-and-run-loops-with-claude-code-thariq-shihipar
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7abb3a7a744c8)
