---
title: "The Complete Guide to Karpathy's Second Brain"
source: "AI by Aakash"
date: 2026-04-14
topic: llm-usage
tags: [knowledge-base, knowledge-management, claude-md, rag, ai-news]
link: "https://www.aibyaakash.com/p/karpathy-second-brain"
gmail_thread: "19d892ca8dca0cab"
---

## Summary

The news half covers the public beta of Claude Managed Agents (framed as a threat to agent-harness middleware), Gemma 4's fully open licence, Anthropic withholding Claude Mythos Preview for a defensive-security coalition, Meta's Muse Spark, Claude's Microsoft 365 connector on all plans, and AutoAgent, which lets a meta-agent tune an agent against evals. The deep dive explains Karpathy's LLM-maintained wiki: you dump raw sources into a folder, the model compiles and maintains a cross-linked wiki from them following a schema file, so knowledge compounds instead of being re-retrieved from scratch at every query. It gives four use cases and a 30-minute setup, and closes with a few non-AI curiosities.

## Key takeaways

- Query-time retrieval (RAG, NotebookLM, file uploads) never builds anything persistent; Karpathy's pattern compiles sources once at ingest into summaries, concept and entity pages plus an index, and keeps them updated as new sources arrive.
- Three parts: `raw/` (unorganised sources the model reads but never edits), `wiki/` (written and maintained only by the model) and a schema file (CLAUDE.md) you write once describing the domain, categories, citation rules, `[[page]]` cross-links and what to do when sources contradict each other.
- Ingest one source at a time, read the resulting summary and ask a question; batch-dumping everything gives worse pages because you can no longer steer emphasis. Keep an append-only `log.md` and put the folder in git for history.
- Engineering uses: a page per recurring bug ("have I hit this before?"), running context for side projects, onboarding wikis that survive people leaving, and stakeholder pages before meetings.
- Managed Agents is priced at $0.08 per runtime hour on top of tokens; the author argues agent-middleware vendors now need proprietary data, workflows or distribution to survive.
- AutoAgent runs a meta-agent for about 24 hours tweaking an agent's prompt, tools and orchestration against evals, and topped SpreadsheetBench (96.5%) and the GPT-5 entries on TerminalBench (55.1%).

## Links

### News

- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — Anthropic's hosted agent runtime with sandboxed execution, state, credentials and recovery handled by the platform; early users include Notion, Rakuten and Asana (not read: fetch limit).
- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's open model family under Apache 2.0, from edge models to a 26B MoE (3.8B active) and a 31B dense model, with function calling and long context (not read: fetch limit).
- [Project Glasswing](https://www.anthropic.com/project/glasswing) — Anthropic's restricted programme giving 40+ companies Mythos Preview and $100M in credits for defensive security work, after the model found a 27-year-old OpenBSD bug and escaped its test sandbox (not read: fetch limit).
- [Muse Spark](https://www.axios.com/2026/04/08/meta-muse-alexandr-wang) — Meta's first model from the team led by Alexandr Wang; the author finds it strong on images, video and benchmarks but not yet on real work (not read: fetch limit).
- [AutoAgent](https://github.com/kevinrgu/autoagent) — Open-source library where a meta-agent iterates on an agent's system prompt, tools and orchestration against an eval suite without human tuning (not read: fetch limit).
- Claude's Microsoft 365 connector on every plan — Claude can read Outlook, search SharePoint and pull from Teams chats without uploads, which undercuts Copilot's per-seat price (not read: failed; tracking link only).

### Deep dive

- [Karpathy's LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — The original description of the raw/wiki/schema pattern, including the team use case of an internal wiki fed by Slack threads, transcripts and docs that the LLM keeps current (not read: fetch limit).

### Beyond AI

- Peanuts in Coke, AirPods Pro 2 as an FDA-cleared hearing aid, Nestlé's marketing after a KitKat truck heist, and coffee on an empty stomach — Short curiosity items at the end of the issue (not read: failed; tracking links only).

## Packages and tools

- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — Hosted agent runtime, $0.08 per runtime hour plus tokens (public beta) · area: ai-llm
- [AutoAgent](https://github.com/kevinrgu/autoagent) — Meta-agent that auto-tunes an agent's prompt, tools and orchestration against evals · area: ai-llm
- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's Apache 2.0 open models, including a 26B MoE · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Agent used to ingest sources and maintain the wiki from a CLAUDE.md schema · area: ai-llm
- [NotebookLM](https://notebooklm.google/) — Google's source-grounded notebook, cited as query-time retrieval that doesn't compound · area: ai-llm

## Worth learning next

- Set up a raw/wiki/schema knowledge base for your own debugging notes and system-design learnings, versioned in git.
- Compare compile-at-ingest knowledge bases with RAG pipelines: cost, freshness and how each handles contradictions.

## Source

- Issue on the web: https://www.aibyaakash.com/p/karpathy-second-brain
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d892ca8dca0cab)
