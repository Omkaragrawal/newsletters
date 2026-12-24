---
title: "Build a Claude Code Personal OS Step by Step in 40 Minutes | Moritz Kremb"
source: "Peter Yang (Behind the Craft)"
date: 2026-05-10
topic: llm-usage
tags: [claude-code, personal-os, agent-skills, agent-memory, openclaw]
link: "https://creatoreconomy.so/p/build-a-claude-code-personal-os-step-by-step-moritz"
gmail_thread: "19e12334abd18cd2"
---

## Summary

Peter Yang interviews Moritz Kremb, who runs his email, content pipeline and grocery shopping from a personal OS built in Claude Code. The episode covers why Moritz moved off OpenClaw for reliability reasons, the folder layout that holds his memory, how he chooses between CLIs, MCP servers and raw APIs, skills for repeated tasks, and local versus remote scheduled routines. The emailed takeaways are cut off after the first section; the full list is on the web post.

## Key takeaways

- Structure a personal agent OS in four layers: a folder with memory files read at the start of each session, tools (APIs, MCP servers, CLIs), skills for repeated tasks, and routines that run on a schedule.
- Get the folder structure right before adding tools or skills, so context stays organised as the system grows.
- A memory loop (the agent writes back what it learned to files it reads next session) is what makes Claude Code feel like it remembers.
- Picking CLI vs. MCP vs. API per tool matters for reliability and context cost; the episode walks through the trade-off.
- Reliability, not features, drove the switch from an always-on OpenClaw daemon to Claude Code with explicit routines.

## Links

- Episode on YouTube, Apple Podcasts and Spotify — Full 40-minute walkthrough with chapters from OpenClaw trade-offs to first-build tips. (not read: link not resolved)
- Moritz Kremb — The guest's own channel and resources. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used here as the core of a personal OS. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Always-on open-source agent that Moritz moved away from over reliability. · area: ai-llm
- [Linear](https://linear.app) — Issue tracker; its new Agent reads roadmap, issues and code context (sponsor mention). · area: devops-infra

## Worth learning next

- Design a memory-file convention (who you are, tools, past decisions) and a write-back step for your own coding agent sessions.
- When to wrap a service as an MCP server versus a CLI the agent shells out to.

## Source

- Issue on the web: https://creatoreconomy.so/p/build-a-claude-code-personal-os-step-by-step-moritz
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e12334abd18cd2)
