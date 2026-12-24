---
title: "The Sequence Opinion #852: The Bitter Lessons for Agentic Interfaces: A CLI for EVERYTHING"
source: "TheSequence"
date: 2026-04-30
topic: ai-engineering
tags: [cli, mcp, agent-design, bitter-lesson, agent-infrastructure]
link: "https://thesequence.substack.com/p/the-sequence-opinion-852-the-bitter"
gmail_thread: "19dddde536e44204"
---

## Summary

Jesus Rodriguez argues that building agentic systems feels clunky because we hand LLMs dozens of narrowly scoped MCP tools with JSON schemas and long integration guides, when the models are already fluent in shell from having seen every man page, Stack Overflow answer and dotfile. His thesis is that the next phase of agentic SaaS is neither chat UIs nor ever more elaborate tool infrastructure, but a complete command-line surface for each product, built as the primary interface for non-human users. Only the opening is free; the "bitter lesson applied to interfaces" argument is paywalled.

## Key takeaways

- Play to the model's training data: shell commands, pipes and standard CLI conventions are something LLMs already know deeply, while bespoke tool schemas must be learned from your prompt each time.
- Large curated MCP tool lists constrain the agent to the designer's foresight; a full CLI lets it compose operations (pipe, filter, script) the designer never planned.
- Expect SaaS products to ship a parallel CLI aimed at agents, treated as a first-class interface rather than a developer convenience, since agents are becoming most of the users.
- This is a Bitter Lesson argument: general, composable interfaces that let a capable model improvise beat hand-engineered integration layers as models improve.

## Links

- [The Sequence Opinion #852](https://thesequence.substack.com/p/the-sequence-opinion-852-the-bitter) — The full essay; only the introduction and thesis are free. (not read: paywall)

## Worth learning next

- Designing a CLI for your own backend service that an agent could use (stable flags, JSON output, good `--help`), and how it compares to exposing MCP tools.
- Sandboxing and permissions for agents that get shell access.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-852-the-bitter
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dddde536e44204)
