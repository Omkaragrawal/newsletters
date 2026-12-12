---
title: "How to Build a Software Factory and Not Fuck Up. Part 1: Why"
source: "Architecture Weekly"
date: 2026-10-13
topic: llm-usage
tags: [coding-agents, ai-assisted-development, system-design, engineering-practices]
link: "https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and"
gmail_thread: "1a135af37260617f"
---

## Summary

The opening article of a series on building an AI "software factory" at the author's company. It argues that the classic PM -> design -> dev -> QA flow, full of lossy hand-offs, breaks once AI can do every box, and business now expects much faster delivery. Engineers' remaining job shifts to clarifying requirements, system design and production debugging, which makes architecture more important, not less.

## Key takeaways

- Every arrow in the traditional SDLC is a hand-off and a loss; now that agents can research, design UI, code and test (e.g. with Playwright or browser MCP), the longest step is understanding what to build.
- A software factory is "software that produces quality software on its own, according to your standards, from product instructions alone" and it has to be built deliberately.
- Two principles: do the right things (clear requirements, Definition of Ready, the factory asks instead of guessing) and do things right (architecture context, rules, ADRs, design approval).
- Engineers take on requirement clarification directly with clients, system design, and debugging production issues.
- Ignoring architecture used to hurt in six months; with agents shipping fast it can hurt within two weeks.
- Later parts cover ticket templates, CLAUDE.md structure and anti-pattern rules, the ticket state machine, and real incidents and numbers.

## Links

- [Why IDEs are dying](https://www.orbit.build/blog/why-ides-are-dying) — Orbit argues that IDEs only loosely tie together the many tools development now needs and take too much setup, and proposes a "unified development environment" with agents, browser, terminal and deployment built in, predicting IDEs become legacy within about five years.
- [How to build a Software Factory and not screw up. Part 2: Doing the right thing](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-14e) — The next part of the series, on giving the factory clear task definitions and formal acceptance criteria, resolving ambiguity before work starts, and ticket templates.

## Packages and tools

- [Cursor](https://cursor.com/) — AI-first code editor cited as part of the shift in how code gets written. · area: ai-llm
- [Windsurf](https://windsurf.com/) — AI code editor mentioned alongside Cursor. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, one of the agents the factory runs on. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent named as another option. · area: ai-llm
- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent mentioned among the agent choices. · area: ai-llm
- [Playwright](https://www.npmjs.com/package/playwright) — Browser automation library that lets agents test what they build. · area: testing
- [Chrome DevTools MCP](https://www.npmjs.com/package/chrome-devtools-mcp) — MCP server that gives agents control of a Chrome browser for checking UI work. · area: testing

## Worth learning next

- Writing a Definition of Ready and ticket template that a coding agent can execute.
- Encoding architecture rules and ADRs as agent context for a Node.js backend.

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a135af37260617f)
