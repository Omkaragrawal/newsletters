---
title: "Genie Lessons from Genie Sessions: Prose as a Programming Language"
source: "Software Design: Tidy First?"
date: 2026-05-26
topic: llm-usage
tags: [claude-code, agent-design, context-management, contracts, agentic-engineering]
link: "https://tidyfirst.substack.com/p/genie-lessons-from-genie-sessions"
gmail_thread: "19e6456b22bdc134"
---

## Summary

Kent Beck recaps a live session (sponsored by OpenProse) with one of OpenProse's founders. OpenProse lets you write programs in structured English and run them with a coding agent such as Claude Code. In a few minutes they built a "coastal walk" service that gathered tides, weather, fog and moon phase. The post pulls out the design ideas underneath: contract blocks wired by an inversion-of-control container, and sub-agents that pass file paths instead of data.

## Key takeaways

- Each prose component declares a `requires` block (what the caller must provide) and an `ensures` block (a postcondition siblings can rely on); a container wires components by matching ensures to requires, like Spring does for Java beans.
- Sub-agents write big outputs (a PDF analysis, a research dump, a tide chart) to files and return only the path, so the main agent's context stays small: context management done at the file-system level.
- Refactoring still applies: a component that grows gets an "extract method", usually by asking the agent to do it.
- The answer to "natural language is too ambiguous to program in" is empirical: find the edges by trying. LLM primitives are ~1000x slower than VM instructions but so much larger that on the right problems it evens out.
- Industry direction: declare the outcome, let the agent find the path (Codex `/goal`, Anthropic's Outcomes in the API, OpenProse at the framework level).

## Links

- [OpenProse](https://openprose.ai) — Project site for the framework that runs structured-English programs with an AI agent; the post says it is open source on GitHub (not read: fetch limit).
- [Genie Lessons from Genie Sessions (Kent Beck)](https://newsletter.kentbeck.com/p/genie-lessons-from-genie-sessions) — The post on Kent Beck's newsletter domain, with the 54-minute session video; covers the requires/ensures contracts, prose refactoring and file-pointer context passing.

### Related posts on the newsletter

- [Genie Lessons: Nobody Wants Agents](https://newsletter.kentbeck.com/p/genie-lessons-nobody-wants-agents) — Earlier Genie Lessons post linked from the page (not read: fetch limit).
- [Genie Sessions: TCR Skill](https://newsletter.kentbeck.com/p/genie-sessions-tcr-skill) — Session on a test && commit || revert skill for coding agents (not read: fetch limit).
- [Augmented Coding is Good For Exploration](https://newsletter.kentbeck.com/p/augmented-coding-is-good-for-exploration) — Essay on using augmented coding to explore ideas (not read: fetch limit).

## Packages and tools

- [OpenProse](https://openprose.ai) — Framework for writing programs as structured English with requires/ensures contracts, run by a coding agent such as Claude Code · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used here as the runtime for prose programs · area: ai-llm

## Worth learning next

- Design by contract (preconditions and postconditions) and how it maps to agent skill and tool definitions.
- Passing artifacts by reference (files, object storage keys) between sub-agents to keep context windows small.

## Source

- Issue on the web: https://tidyfirst.substack.com/p/genie-lessons-from-genie-sessions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6456b22bdc134)
