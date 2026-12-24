---
title: "Build Your Own 100% Local AI Second Brain"
source: "Daily Dose of Data Science"
date: 2026-07-08
topic: llm-usage
tags: [second-brain, knowledge-graph, background-agents, obsidian, local-llm]
link: "https://blog.dailydoseofds.com/p/build-your-own-100-local-ai-second-01b"
gmail_thread: "19f42b65aa1f2c25"
---

## Summary

Avi Chawla's issue picks up Karpathy's "LLM wiki" idea: instead of having an AI re-read raw notes for every question, let it maintain a wiki of your knowledge that compounds over time. Wiring this up by hand (Obsidian vault, Claude Code, schedules, integrations) becomes a project of its own, so the issue walks through a session with the builder of Rowboat, an open-source desktop AI co-worker that does it out of the box. Rowboat adds a "work brain" (background agents that index email, meetings and notes into a self-updating knowledge graph) and "work surfaces" (email client, meeting note taker, browser and code mode) on top of a Claude-desktop-like chat app.

## Key takeaways

- The second-brain pattern works because LLMs don't get bored: an agent will keep cross-references and backlinks up to date and edit many files in one pass, so the knowledge base improves instead of decaying.
- Index once, query many times: background agents turn email, meetings and notes into a knowledge graph ahead of time, so questions hit a curated wiki rather than raw documents.
- Chat is not the best surface for real work; dedicated surfaces (email, meeting notes, browser, code mode with Claude Code or Codex) let human and agent work on the same artefact.
- Guardrails for always-on agents: approvals before actions and separate agent workspaces, plus cron-scheduled agents for recurring jobs.
- You can bring an existing Obsidian vault and connect sources like Slack, X and Fireflies rather than starting from scratch.

## Links

- Daily Dose of Data Science's earlier article on the LLM wiki idea — The authors' own write-up of the same second-brain pattern; only a tracking link was given. (not read: fetch limit)

## Packages and tools

- [Rowboat](https://github.com/rowboatlabs/rowboat) — Open-source AI co-worker desktop app with a self-updating knowledge graph of your work, background agents and work surfaces (about 15K GitHub stars). · area: ai-llm
- [Obsidian](https://obsidian.md) — Markdown note-taking app whose vaults can be imported as the second brain's base. · area: utilities
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, used in Rowboat's code mode and in hand-wired Obsidian setups. · area: ai-llm

## Worth learning next

- Try the LLM-wiki pattern on a small repo of your own notes (like this knowledge base): an agent that updates concept pages and backlinks on each new note.
- Knowledge graphs versus vector search for personal retrieval: when structured links beat embeddings.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-your-own-100-local-ai-second-01b
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f42b65aa1f2c25)
