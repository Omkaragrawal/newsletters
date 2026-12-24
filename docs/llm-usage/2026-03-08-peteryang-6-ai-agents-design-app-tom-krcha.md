---
title: "I Watched 6 AI Agents Design an App Together And It Blew My Mind | Tom Krcha"
source: "Behind the Craft (Peter Yang)"
date: 2026-03-08
topic: llm-usage
tags: [podcast, ai-prototyping, design-systems, multi-agent, mcp, claude-code]
link: "https://creatoreconomy.so/p/i-watched-6-ai-agents-design-an-app-in-real-time-tom-krcha"
gmail_thread: "19ccda5b50fe09a7"
---

## Summary

Episode notes for a conversation with Tom Krcha, CEO of Pencil, a design tool where up to six AI agents work in parallel on a visual canvas. The demo designs a travel app with an agent "swarm", restyles screens on the fly, turns a visual design into a React site with one prompt, and uses design systems to keep AI output consistent. Pencil's files (.pen) are plain JSON, which is what lets coding agents in Cursor or Claude Code read and edit designs where the code lives. The mail includes setup steps; the rest of the top-10 takeaways is cut off.

## Key takeaways

- Storing designs as plain JSON (.pen files) makes them editable by coding agents, so design and code can live in the same repo and toolchain.
- Parallel agents ("swarm mode") can work on one canvas at once; the guest recommends a strong model (Claude 4.6) for best results.
- Setup: the free desktop app (Mac, Windows, Linux), a Cursor extension, or Claude Code connecting over MCP (run `claude` with Pencil open, then `/mcp` to verify).
- A design system is what keeps AI-generated screens consistent across a product.
- The product went from side project to 100K users in about 8 weeks.

## Links

The mail's links are tracking redirects; the episode itself is video.

- [Pencil](https://pencil.dev/) — The design tool demoed in the episode. (not read: fetch limit)

## Packages and tools

- [Pencil](https://pencil.dev/) — Visual design canvas where several AI agents design in parallel; designs are JSON .pen files usable from Cursor and Claude Code (via MCP). · area: frontend-ui
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, connected to Pencil over MCP. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor with a Pencil extension. · area: ai-llm

## Worth learning next

- Keep machine-readable artefacts (designs, specs, configs) as text in the repo so agents can work on them.
- How MCP clients discover and verify servers in Claude Code (`/mcp`).

## Source

- Issue on the web: https://creatoreconomy.so/p/i-watched-6-ai-agents-design-an-app-in-real-time-tom-krcha
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ccda5b50fe09a7)
