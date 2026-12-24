---
title: "Introducing Portent"
source: "Refactoring"
date: 2026-05-20
topic: llm-usage
tags: [knowledge-base, knowledge-management, data-modeling, ai-workflow]
link: "https://refactoring.fm/p/introducing-portent"
gmail_thread: "19e44588a287f0a7"
---

## Summary

Luca Rossi introduces Portent, an open spec for organising knowledge bases for both work and personal life, written after a month of helping teams set up Tolaria. It gives defaults for three things: structures (eight types), relationships (two graph-style links) and lifecycle (capture, organise, archive). The pitch is "Rails for knowledge bases": opinionated defaults that work in any notes tool, extended as you need, and shaped so that AI agents can keep the base consistent.

## Key takeaways

- Classify work on two axes, size (fits in one sitting or not) and recurrence: Responsibilities are recurring and long-running (tracked by KPIs), Projects are one-off and multi-session with a definition of done, Operations are recurring single-sitting procedures, and Tasks are one-off single-sitting items best kept in a task tool, not the knowledge base.
- Operations (repeatable procedures with written instructions) are the biggest surface for handing work to AI agents, since agents add value by owning a recurring set of actions.
- Non-actionable items are Events, Notes, Topics and People; the test is "does it need a status?" If yes, it is one of the actionable types.
- Use only two relationships everywhere: "belongs to" (strong, one-to-many ownership, mostly toward actionable items) and "related to" (weak, many-to-many); their inverses are computed. One small vocabulary across all types makes queries like "find orphaned notes" trivial.
- The author argues graph-style links beat relational schemas (big, rigid) and folders (single parent only) now that agents can enforce consistency and grep anything, so strict schemas and folder traversal matter less.
- Give every note a status: capture fast and messily, organise weekly by asking "what is this?" (type) and "what should I do with it?" (relationships), trash what attaches to nothing, and archive obsolete items so humans and agents skip them by default.

## Links

- [Tolaria](https://github.com/refactoringhq/tolaria) — The author's open-source, Git-backed Markdown knowledge base app, which treats Portent's types, relationships and inbox/organise/archive flow as first-class features and ships a Portent template vault. (not read: fetch limit)

## Packages and tools

- [Tolaria](https://github.com/refactoringhq/tolaria) — Open-source macOS app for Git-backed Markdown knowledge bases with types, relationships and an organise inbox; now has a Portent template · area: utilities

## Worth learning next

- Model your own engineering notes (projects, recurring operations, topics) with just "belongs to" and "related to" links and see what an agent can answer from it.
- Compare graph-style links with a relational schema for a small internal knowledge service, for example Postgres with an edges table versus typed foreign keys.

## Source

- Issue on the web: https://refactoring.fm/p/introducing-portent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e44588a287f0a7)
