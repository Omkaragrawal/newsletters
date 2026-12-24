---
title: "Inside one startup's crazy fast AI-first makeover"
source: "The Pragmatic Engineer"
date: 2026-01-27
topic: llm-usage
tags: [ai-adoption, claude-code, ai-agents, agent-skills, case-study, agent-permissions]
link: "https://newsletter.pragmaticengineer.com/p/ai-first-makeover-craft"
gmail_thread: "19c006f69e3e8d9f"
---

## Summary

A deep dive into Craft Docs (over 1M active users, 20 engineers) and its January 2026 switch to an AI-first way of working. After three years of AI features that didn't stick, the founder built "Craft Agents" over the 2025 holidays: an Electron desktop app, written with Claude Code in about two weeks, that wraps the Claude Agent SDK in an email-client-like UI with data "sources", parallel sessions, skills and a permission system. The company mandated everyone try it; customer support, marketing, HR and finance became its heaviest users, and it was open-sourced under Apache 2.0 on 19 January. The email copy is cut off partway into the section on how engineering itself changed (no code reviews, "weaving in" rather than merging PRs, faster migrations).

## Key takeaways

- Don't ship AI features until they are genuinely useful: Craft's 2022 GPT-3.5 assistant drove a download spike but wasn't sticky, and they deliberately avoided a "Copilot everywhere" rollout that would make users associate AI with uselessness.
- Give agents access to APIs through a proxy that injects credentials: Craft Agents exposes an API "source" to the agent like an MCP server and adds the secrets itself, so the agent never sees them.
- Default agent sessions to read-only ("Explore"), with "Ask to Edit" and fully automatic modes as explicit opt-ins, when non-engineers run agents against production data.
- Support skills that encode a team's runbooks paid off fastest: triage with parallel workers, bug-report processing that cross-checks Linear, drafts a reply and points at code, and user-data enrichment; tickets dropped from 20-30 minutes to 2-3 minutes, and escalations to engineers fell.
- A visual, multitasking UI over the same agent mattered more to non-developers than to developers; most engineers stayed on Claude Code's terminal.
- Open-sourcing under a permissive licence led quickly to "remixing": users ask the agent to modify its own code for personal needs.

## Links

- [MCP deep dive](https://newsletter.pragmaticengineer.com/p/mcp-deepdive) — Earlier Pragmatic Engineer report on how engineers use MCP, given as an example of the longer survey reports the newsletter publishes. (not read: fetch limit)
- [Design-first software engineering: Craft, with Balint Orosz](https://newsletter.pragmaticengineer.com/p/design-first-software-engineering) — Podcast episode on Craft's unconventional, design-led engineering approach and custom rendering stack. (not read: fetch limit)
- [Clawdbot](https://steipete.me/posts/2026/clawdbot) — Peter Steinberger's popular self-hosted personal AI assistant, compared with Craft's unreleased mobile agent "Chaps". (not read: fetch limit)
- [Claude Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview.md) — Anthropic's framework for building agents with Claude Code as a library, which Craft Agents is built on. (not read: fetch limit)
- [Introducing Craft Agents](https://www.craft.do/blog/introducing-craft-agents) — Craft's announcement of the open-source agent interface with sources, parallel sessions, labels-as-workflows and permission modes. (not read: fetch limit)

## Packages and tools

- [Craft Agents](https://github.com/lukilabs/craft-agents-oss) — Open-source (Apache 2.0) Electron desktop UI over the Claude Agent SDK with sources, skills, parallel sessions and permission modes. · area: ai-llm
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — Library for building production agents on the Claude Code harness. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; most Craft engineers kept using it directly. · area: ai-llm
- [Electron](https://www.npmjs.com/package/electron) — Cross-platform desktop app framework used to build Craft Agents for Mac, Windows and Linux. · area: frontend-ui
- [Zendesk](https://www.zendesk.com/) — Support ticketing system used as an agent source; Craft may replace it with an API-first vendor. · area: utilities
- [Linear](https://linear.app/) — Issue tracker the bug-report skill cross-checks and files into. · area: utilities

## Worth learning next

- Building an internal agent with the Claude Agent SDK in Node.js/TypeScript: tool permissions, credential injection and read-only defaults.
- Writing team skills/runbooks for agents (inputs, data sources, required output format) and measuring time per ticket before and after.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/ai-first-makeover-craft
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c006f69e3e8d9f)
