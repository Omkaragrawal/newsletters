---
title: "Introducing Tolaria"
source: "Refactoring"
date: 2026-04-22
topic: llm-usage
tags: [knowledge-management, ai-coding, markdown, adr, coding-agents]
link: "https://refactoring.fm/p/introducing-tolaria"
gmail_thread: "19db43cb76171c23"
---

## Summary

Luca Rossi releases Tolaria, a free, open-source macOS app for managing large Markdown knowledge bases, built entirely by AI agents (about 100K lines of Rust and React he says he never wrote and rarely read). He explains the belief behind it: AI helps most the people who capture and organise their own context, so that context should live in plain files they control, usable by several agents at once. The post covers its principles (files, Markdown with YAML frontmatter, Git, open source, rich keyboard-first UX), its main parts (sidebar with inbox, types, favourites and saved views; note list; editor with wikilinks; Git status and AutoGit), and what the repo offers as a living example of AI-built software.

## Key takeaways

- Build the knowledge base for agents as plain Markdown files with YAML frontmatter in a Git repo: portable, offline, easy for any AI to read and write, with history and authorship of human versus agent changes for free.
- An AI-only codebase can scale if it is well documented: Tolaria reached 100K lines, 1,900+ commits, 3,000+ tests and 70 ADRs, and the author says the AI gets ADRs and doc updates right over 90% of the time, which he still reviews.
- Architecture, abstractions, getting-started and vision docs plus a collection of ADRs give agents enough context for "creative" tasks like writing feature specs or making non-trivial tech choices.
- Separate capture from organisation (an inbox reviewed weekly), give every note a type, and use saved filter views (stored as YAML, which agents can also create) rather than relying on folders.
- Git can double as the safety net and sync layer: no trash bin, deleted notes are recovered from history, and an opt-in AutoGit mode commits and pushes on idle or focus change.

## Links

- [Tolaria on GitHub](https://github.com/refactoringhq/tolaria) — The open-source repository, which the author keeps as a living artefact of his AI coding workflow. (not read: fetch limit)
- [Tolaria architecture doc](https://raw.githubusercontent.com/refactoringhq/tolaria/main/docs/ARCHITECTURE.md) — One of the docs the post recommends reading, alongside abstractions, getting started, the ADR collection and the vision doc. (not read: fetch limit)
- [Karpathy's LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — The LLM-maintained wiki pattern that Tolaria is the author's own version of. (not read: fetch limit)
- [Updates to my AI coding workflow](2026-04-08-refactoring-updates-ai-coding-workflow.md) — The earlier Refactoring post where Tolaria was teased, filed in this knowledge base.
- The Loom walkthroughs (workspace organisation, inbox workflow, saving web resources), the Tiago Forte reference and the AI Club page were tracking redirects only and could not be resolved. (not read: failed)

## Packages and tools

- [Tolaria](https://github.com/refactoringhq/tolaria) — Free, open-source macOS app for Git-backed Markdown knowledge bases with types, views, wikilinks and AutoGit. · area: utilities
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent the author pairs with Tolaria for memory and procedures. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent mentioned as writing research into the shared vault. · area: ai-llm

## Worth learning next

- Writing ADRs and architecture docs that agents can use as context, and keeping them current.
- Structuring a Markdown plus YAML frontmatter knowledge base (like this one) so agents can query it reliably.

## Source

- Issue on the web: https://refactoring.fm/p/introducing-tolaria
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db43cb76171c23)
