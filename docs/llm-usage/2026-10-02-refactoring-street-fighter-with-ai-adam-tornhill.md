---
title: "Refactoring Street Fighter With AI — with Adam Tornhill"
source: "Refactoring"
date: 2026-10-02
topic: llm-usage
tags: [refactoring, legacy-code, coding-agents, code-health, claude-code]
link: "https://refactoring.fm/p/refactoring-street-fighter-with-ai"
gmail_thread: "1a0fb72991d84b0f"
---

## Summary

A podcast episode with Adam Tornhill (CodeScene founder, author of Your Code as a Crime Scene) on using AI agents to refactor a decompiled Street Fighter 3 codebase of about 300K lines of C in a few days, and on how CodeScene runs agentic development day to day. Free preview only: the email has the show notes and the first section of the host's paid summary.

## Key takeaways

- The codebase started at a code-health score of 5.4 out of 10 (about the enterprise average); Tornhill argues code needs roughly 9.5 or more to be "AI-optimal" for agents to work on cheaply.
- The behaviour safety net was the game's existing test trick: hashing every rendered frame and comparing hashes, which let agents verify refactors did not change behaviour.
- Preparation took about two weeks part-time; the uplift itself took a few days and about $4,000 in API tokens, versus an estimated 12 to 18 months for a manual rewrite.
- They mainly used Claude Code with Opus; GPT models refactored competently but were weaker at documenting and extending the shared refactoring playbook.
- The claimed payoff: healthier code made later AI-built features cheaper and better, so refactoring is an investment in agent productivity.

## Packages and tools

- [CodeScene](https://codescene.com/) — Code health and behavioural code analysis tool used to score the codebase before and after. · area: build-tooling

## Worth learning next

- Characterisation and golden-master tests before AI-driven refactors of legacy Node.js code

## Source

- Issue on the web: https://refactoring.fm/p/refactoring-street-fighter-with-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fb72991d84b0f)
