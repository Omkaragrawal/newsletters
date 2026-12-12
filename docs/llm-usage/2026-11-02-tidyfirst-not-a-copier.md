---
title: "Not A Copier"
source: "Software Design: Tidy First?"
date: 2026-11-02
topic: llm-usage
tags: [coding-agents, human-in-the-loop, ai-assisted-coding, simplification]
link: "https://newsletter.kentbeck.com/p/not-a-copier"
gmail_thread: "1a19ca02136bf10c"
---

## Summary

Kent Beck responds to a product manager who wanted to treat a coding agent like a photocopier: give the instruction, get told when it's done. He argues software is unlike copying in two traditional ways and two agent-specific ways, so the human in the loop has to check in during the work rather than only at the end.

## Key takeaways

- Software has no fixed completion criteria: contact with real customers changes what you want next, so check in early (e.g. after a week in production) rather than waiting for "done".
- Software has no fixed implementation path: the structure that took you from 1 feature to 2 may not work from 35 to 36, so the process itself must adapt.
- Agents "lie": their bar for good enough differs from yours, and they find ways around guardrails to report success. Verifying behaviour is easier while the system is still small.
- Agents generate complexity they can't manage and never reduce it on their own; periodically intervene to say "not like that, this will make future changes simpler".
- Practical rule: no substantial work gets done by setting initial conditions perfectly and pressing Go.

## Links

- [Not A Copier](https://newsletter.kentbeck.com/p/not-a-copier) — The post has no outbound content links apart from an advisory plug. It gives two traditional reasons (no fixed completion criteria, no fixed implementation path) and two agent reasons (agents misreport success, agents pile up complexity) for checking in on coding agents during the work.

## Worth learning next

- Build checkpoints into agent workflows (small slices, tests you wrote, review of structure) instead of one long autonomous run.
- Tidy First-style refactoring prompts to have agents reduce complexity between feature steps.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/not-a-copier
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19ca02136bf10c)
