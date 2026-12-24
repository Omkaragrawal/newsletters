---
title: "I Open-Sourced Claude Code Setup and 5 Claude Skills For You: AI Update #16"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-05
topic: llm-usage
tags: [claude-code, agent-skills, claude-md, agent-memory, ai-news]
link: ""
gmail_thread: "19cba78a88d77a61"
---

## Summary

Aakash Gupta's weekly AI update opens with news (Nano Banana 2, Anthropic declining a Pentagon contract, Perplexity on Samsung phones, Perplexity Computer, Cowork scheduled tasks, WorkOS and OpenAI raises) and then gives a starter kit for Claude Code and Claude Cowork. The kit has three parts: importing memory from another assistant, five ready-made skills in a public repo, and a starter CLAUDE.md plus PRD-writer skill for product managers. The message is that persistent context and skills, not one-off prompts, are what make the tools consistently useful.

## Key takeaways

- A good skill encodes a whole workflow (decision points, output format, anti-patterns) so output quality on the fiftieth run matches the first; skills are not always auto-invoked, so name them in the prompt ("Use the LinkedIn Post Writer skill").
- Install shared skills by copying them into the project's `.claude/skills/` folder; Claude Code loads them on start. The repo ships a SKILL-TEMPLATE.md for writing your own.
- A CLAUDE.md should state your role and product, north-star metrics, document structure, writing-style rules and named review personas ("review as engineer", "review as skeptic") so the agent stops asking and stays consistent.
- The PRD-writer skill asks 3 to 5 clarifying questions first, follows a fixed outline (hypothesis, problem with data, strategic fit, solution, metrics, non-goals) and inserts `[NEED: data from X]` placeholders instead of inventing facts, a pattern worth copying for any generated spec.
- Memory import: ask the old assistant to dump every stored memory verbatim in one code block, then paste it into Claude's memory import (Settings > Capabilities), not into a normal chat.
- News items: Nano Banana 2 pairs Pro-level image quality with Flash speed, readable in-image text and about 4x cheaper API pricing; OpenAI's raise splits a "stateless API" (Microsoft) from a "stateful runtime environment" (Amazon).

## Links

### News

- Nano Banana 2 launch — Google's new image model combining Pro quality with Flash speed and live web knowledge; only a tracking link was given. (not read: failed)
- Anthropic declines the Pentagon's terms — Report that Anthropic walked away from a $200M defence contract over removing safety limits and was labelled a supply-chain risk; only a tracking link was given. (not read: failed)
- Perplexity on Samsung Galaxy S26 — Perplexity's Sonar API now powers Bixby search; only a tracking link was given. (not read: failed)
- DeepSeek V4 and smuggled Blackwell chips — Report that DeepSeek's next model was trained on restricted Nvidia hardware; only a tracking link was given. (not read: failed)
- Perplexity Computer — Background agent that splits a task and routes subtasks across 19 models; only a tracking link was given. (not read: failed)
- Cowork scheduled tasks — Claude Cowork can now run tasks on a schedule; only a tracking link was given. (not read: failed)
- WorkOS raises $100M — SSO and directory-sync vendor valued at $2B, with most AI labs as customers; only a tracking link was given. (not read: failed)
- OpenAI raises $110B — Funding round with distinct Microsoft and Amazon arrangements; only a tracking link was given. (not read: failed)

### Guides

- [Steal 6 of My Claude Skills: AI Update #2](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Earlier issue walking through six more skills and the reasoning behind each. (not read: fetch limit)
- [I built a PM OS in Claude Code](https://www.news.aakashg.com/p/pm-os) — Fuller Claude Code setup for product work that extends the starter kit. (not read: fetch limit)

## Packages and tools

- [pm-claude-skills](https://github.com/aakashg/pm-claude-skills) — Five Claude skills (LinkedIn post writer, idea validator, prompt engineer, product designer review, status update writer) plus a skill template. · area: ai-llm
- [pm-claude-code-setup](https://github.com/aakashg/pm-claude-code-setup) — Starter CLAUDE.md and a PRD-writer skill for Claude Code. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's agentic coding tool the kit targets. · area: ai-llm
- [Nimbalyst](https://nimbalyst.com) — Visual workspace that shows and diffs what Claude Code or Codex edits (sponsor). · area: ai-llm
- [NotebookLM](https://notebooklm.google.com) — Google's source-grounded research notebook. · area: ai-llm

## Worth learning next

- Writing a CLAUDE.md for a Node.js backend repo: conventions, commands, review personas and do-not-touch areas.
- Turning a recurring engineering document (design doc, incident report) into a skill with clarifying questions and `[NEED: ...]` placeholders.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cba78a88d77a61)
