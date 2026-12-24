---
title: "How OpenClaw's Creator Uses AI to Run His Life (Full Demo) | Peter Steinberger"
source: "Peter Yang (Behind the Craft)"
date: 2026-02-01
topic: llm-usage
tags: [personal-agents, coding-agents, codex, mcp, cli]
link: "https://creatoreconomy.so/p/how-openclaws-creator-uses-ai-peter-steinberger"
gmail_thread: "19c198b70905515a"
---

## Summary

Podcast episode with Peter Steinberger, creator of OpenClaw (earlier called Molt), a personal AI assistant that runs on your own computer and drew about 2M visitors in a week. He demos everyday uses (checking in to flights, controlling lights and his bed, reviewing a night of security-camera footage) and shares contrarian views on AI coding workflows. The email carries the chapter list and the first three of ten takeaways; the rest is cut off.

## Key takeaways

- Prefer CLIs over MCP servers: an agent can run a CLI, read its `--help` and from then on use it, so most MCP servers could just be CLIs.
- Skip "plan mode": it was a workaround for older models; saying "let's discuss" and talking the change through works better with current models.
- He defaults to Codex for coding because it handles big codebases with fewer mistakes and less hand-holding, and uses Claude Opus where personality matters.
- The "agentic trap": elaborate multi-agent workflows tend to produce slop; simple loops with a human in the conversation do better.
- A local assistant with access to your devices and accounts can replace many single-purpose phone apps; the best way to learn what it can do is to play with it.

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI assistant that runs locally and acts across your apps, devices and messaging channels (formerly Molt). · area: ai-llm
- [Codex](https://www.npmjs.com/package/@openai/codex) — OpenAI's coding agent, the guest's default for large codebases. · area: ai-llm

## Worth learning next

- Wrapping internal tooling as small, well-documented CLIs that coding agents can discover through `--help`, versus building MCP servers.
- Permission and sandboxing models for a local agent that can act on your accounts and devices.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-openclaws-creator-uses-ai-peter-steinberger
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c198b70905515a)
