---
title: "AI coding tools hit a nerve, and MCP's enterprise push"
source: "The New Stack"
date: 2026-04-10
topic: llm-usage
tags: [digest, coding-agents, deskilling, mcp, cursor, ai-agents]
link: ""
gmail_thread: "19d7781ed6fb50ed"
---

## Summary

Issue 515 of The New Stack's weekly mail looks back at the most-read stories of the week. The runaway leader was a reported piece on senior developers who feel re-energised by Claude Code and other LLM tools yet worry that their own coding ability is fading, and what that means for code quality. Other picks cover Cursor 3 turning the IDE into a fallback behind an agent-management console, a tutorial on building your own MCP server, Anthropic's limited release of Claude Mythos to security partners, a look at how OpenAI's AI-safety spending compares with its promises, Claude Managed Agents (Anthropic hosting agent infrastructure for you), and Niantic Spatial's Scaniverse world-mapping push. A Makers podcast covers Akamai's edge-first AI inference with WebAssembly. Sponsor slots, webinar and event promos and the roadmap.sh course ad are left out. Links in the mail are tracking redirects; clean URLs below were found by title, and the fetch budget had run out, so bullets are from the issue's text.

## Key takeaways

- The skill-atrophy worry is now mainstream: developers who lean on agents report losing fluency in writing code themselves, so keep deliberately doing some work by hand (debugging, reading diffs line by line) to stay able to review what agents produce.
- Cursor 3 bets that the main surface is an agent-management console with parallel agents, and the editor becomes the fallback for when you need to step in; review and orchestration skills matter more than typing speed.
- Hosted agent runtimes (Claude Managed Agents) aim to remove the months of sandboxing, state and tool-plumbing work that keeps teams from shipping agents to production; weigh that against lock-in to one vendor's runtime.
- MCP keeps moving into enterprise use, and writing a small MCP server of your own is the quickest way to understand how agents reach tools and data.
- Frontier models are starting to be released first to security partners only (Claude Mythos), a sign that offensive-security capability is now a gating concern for model launches.

## Links

### Week in review

- Edge-forward: Akamai eyes sweet spot between centralized and decentralized AI inference (The New Stack Makers) — Akamai's Lena Hall and Thorsten Hans on running AI inference at the edge with WebAssembly and distributed cloud to cut latency. (not read: link not resolved)
- ["I started to lose my ability to code": the AI coding tools reckoning](https://thenewstack.io/ai-coding-tools-reckoning/) — David Cassel's reported piece on senior developers finding new energy with Claude Code and LLMs while fearing their own skills and code quality are eroding. (not read: fetch limit)
- [Cursor's $2 billion bet: the IDE is now a fallback, not the default](https://thenewstack.io/?p=22819128) — Janakiram MSV on Cursor 3 replacing the editor-centric layout with a console for running and managing agents. (not read: fetch limit)
- Build your own MCP server (Jessica Wachtel) — A step-by-step tutorial for writing an MCP server, recommended as the starting point for MCP. (not read: link not resolved)
- Claude Mythos launches for select cybersecurity partners — Anthropic's most capable model so far, released only to chosen security partners at first. (not read: link not resolved)

### Other reader favourites

- Sam Altman promised billions for AI safety: here's what OpenAI actually spent — How OpenAI's safety commitments fell short on hallucinations, deceptive alignment and oversight. (not read: link not resolved)
- [With Claude Managed Agents, Anthropic wants to run your AI agents for you](https://thenewstack.io/with-claude-managed-agents-anthropic-wants-to-run-your-ai-agents-for-you/) — Anthropic hosts the runtime, sandboxing and state for agents so enterprises can skip building that infrastructure. (not read: fetch limit)
- [Niantic Spatial wants to map the 80% of the economy AI can't see](https://thenewstack.io/?p=22819369) — Niantic Spatial launches Scaniverse to build world models from 3D mapping and visual positioning for robots and developers. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's terminal coding agent, at the centre of the skill-atrophy debate. · area: ai-llm
- [Cursor](https://cursor.com/blog/cursor-3) — AI editor; version 3 puts an agent-management console first and the IDE second. · area: ai-llm
- [Claude Managed Agents](https://thenewstack.io/with-claude-managed-agents-anthropic-wants-to-run-your-ai-agents-for-you/) — Anthropic-hosted runtime for running production agents. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting agents to tools and data. · area: ai-llm
- [Scaniverse](https://nianticspatial.com/blog/scaniverse) — Niantic Spatial's 3D scanning app feeding its world models. · area: ai-llm

## Worth learning next

- Write a small MCP server in Node.js that exposes one internal API, to see how agents call tools end to end.
- Set a personal rule for agent-written code (read every diff, write tests yourself) so review skills don't erode.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7781ed6fb50ed)
