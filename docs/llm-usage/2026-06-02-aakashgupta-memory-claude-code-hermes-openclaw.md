---
title: "I Built You Memory for Claude Code, Hermes, and OpenClaw"
source: "Product Growth (Aakash Gupta)"
date: 2026-06-02
topic: llm-usage
tags: [agent-memory, claude-code, knowledge-base, context-engineering]
link: "https://www.news.aakashg.com/p/claude-code-memory-system"
gmail_thread: "19e85938f1d463a2"
---

## Summary

The author tested two popular agent memory approaches, Garry Tan's GBrain (ambient capture from an always-on phone agent, consolidated overnight) and Karpathy's LLM Wiki "second brain" (you curate sources and the model compiles an interlinked wiki), on his Claude Code operating systems and found neither fits. He ships two free markdown recipes an agent can follow to add each style of memory to any harness, and a paid Claude Code memory layer that combines both. The free part of the post explains where each approach shines and fails.

## Key takeaways

- Ambient capture (append-only inbox, filed as you talk, consolidated later) wins for on-the-go notes and screenshots; curated wiki compilation wins for bounded, deliberate work like quarterly planning.
- Make memory consolidation cite a source on every claim and write a CONFLICT marker when sources disagree, instead of silently overwriting older facts.
- A single-index wiki starts straining around a hundred sources, and memory without a lifecycle blurs hypotheses and decisions; tag entries by status.
- Keep the compile step idempotent and add a lint pass for dead links and orphan pages so re-running it is safe.
- Plain markdown files, no database, are enough for a working agent memory layer; the recipe is a file you point the agent at and say "follow this".

## Links

- [Product requirements documents (PRDs) guide](https://www.news.aakashg.com/p/product-requirements-documents-prds) — Traces how PRDs changed since the mid-2000s, grades a real PRD harshly, and covers templates, a five-step process and common mistakes; most of it is for paid subscribers. (not read: paywall)
- [GBrain](https://www.aibyaakash.com/p/gbrain) — The author's earlier write-up of Garry Tan's ambient-capture memory system. (not read: fetch limit)
- [Karpathy second brain for PMs](https://www.news.aakashg.com/p/pm-karpathy-second-brain) — His earlier guide to Karpathy's LLM Wiki pattern applied to product work. (not read: fetch limit)
- [PM OS](https://www.news.aakashg.com/p/pm-os) — His Claude Code based operating system for product managers, the main target for this memory layer. (not read: fetch limit)
- [Job Search OS](https://www.news.aakashg.com/p/job-search-os) — A sibling Claude Code setup for running a job search. (not read: fetch limit)
- [Karpathy second brain](https://www.aibyaakash.com/p/karpathy-second-brain) — Another write-up of Karpathy's compiled-wiki approach. (not read: fetch limit)
- [Hermes agent guide](https://www.news.aakashg.com/p/hermes-agent-guide) — Guide to the Hermes agent harness. (not read: fetch limit)
- [OpenClaw](https://www.news.aakashg.com/p/openclaw-fka-moltbot-fka-clawdbot) — Guide to the OpenClaw harness (formerly Moltbot and Clawdbot). (not read: fetch limit)
- [Hermes agent](https://www.aibyaakash.com/p/hermes-agent) — Short demo of the ambient memory recipe running in Hermes over Telegram. (not read: fetch limit)
- [add-gbrain-ambient-memory-to-any-agent.md](https://drive.google.com/file/d/1HVViTtHf9YhiEYz4KidKtoUcSzWGkZyA/view) — The free recipe file that adds GBrain-style ambient capture and consolidation to an agent. (not read: fetch limit)
- [add-a-karpathy-wiki-to-your-os.md](https://drive.google.com/file/d/1puLckku8wGqjv6c6gkeILP6ofVeyOYwu/view) — The free recipe that scaffolds a raw/ folder and compiled, cited wiki in Claude Code. (not read: fetch limit)
- [How to rock your annual planning](https://www.news.aakashg.com/p/how-to-rock-your-annual-planning) — Planning guide used as the example of deliberate, bounded work where a curated wiki shines. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent the combined memory layer targets · area: ai-llm
- [GBrain](https://github.com/garrytan/gbrain) — Garry Tan's ambient-capture memory system for agents · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Always-on personal agent harness · area: ai-llm

## Worth learning next

- Designing agent memory with provenance, conflict markers and lifecycle states
- Context engineering for long-running Claude Code projects (CLAUDE.md, hooks)

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-code-memory-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e85938f1d463a2)
