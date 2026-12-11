---
title: "How to Build a Software Factory and Not Fuck Up. Part 1: Why"
source: "Architecture Weekly"
date: 2026-10-13
topic: llm-usage
tags: [coding-agents, ai-assisted-development, system-design, engineering-practices]
link: "https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and"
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

## Worth learning next

- Writing a Definition of Ready and ticket template that a coding agent can execute.
- Encoding architecture rules and ADRs as agent context for a Node.js backend.
