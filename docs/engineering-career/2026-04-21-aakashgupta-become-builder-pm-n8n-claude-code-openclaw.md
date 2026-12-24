---
title: "How to Become a \"Builder PM\" with n8n, Claude Code, and OpenClaw | Mahesh Yadav"
source: "Product Growth (Aakash Gupta)"
date: 2026-04-21
topic: engineering-career
tags: [ai-pm, ai-agents, claude-code, n8n, openclaw, agent-memory]
link: "https://www.news.aakashg.com/p/how-to-become-a-builder-pm"
gmail_thread: "19dad1f11839cf26"
---

## Summary

Podcast write-up with Mahesh Yadav (ex-Google, AWS, Meta, Microsoft) on what a "builder PM" is, prompted by LinkedIn replacing its APM programme with an Associate Product Builder track. It separates PMs who ship customer-facing product solo from PMs who build internal agents for their own work, then walks a three-tool path (n8n to learn, Claude Code to build, the OpenClaw pattern to delegate), the four components every agent needs, a self-improving "learner loop", and a 10-week roadmap. It also names cases where building is the wrong bet, such as regulated and error-prevention roles.

## Key takeaways

- A self-improving agent loop: every run writes a timestamped job folder (input, AI output, the version a human actually shipped); a scheduled subagent every 30 minutes diffs AI output against the shipped version into `learner.md`, and when the same correction appears 5 times over 5 days it proposes a checklist edit that a human approves; it never edits the skill on its own.
- Every working agent has four parts: model (intelligence), tools (search APIs, file processors, MCP servers, bash), memory (session, long-term and structured) and knowledge (your own documents via RAG); a "dumb" agent is usually missing one.
- The RAG recipe used in the demos: chunk documents into 1,000-character pieces with 200-character overlap, embed, store in a vector DB, retrieve at query time; a contract analyser built this way answered from the actual MSA clauses instead of generic advice.
- Tool choice by stage: n8n shows every node visibly and is great for 2-3 weeks of learning but has no code mode, versioning or tests; Claude Code is where real skills live; OpenClaw is a pattern (delegate via chat to a fully sandboxed machine, any model) that cloud vendors are copying.
- Agents now sustain multi-hour tasks (METR benchmarks; frontier models running coding jobs for 3-6 hours), so the job shifts from prompting an agent to designing the system it runs inside.
- In a team, keep one canonical version of each skill in a shared repo with light review, or you get skill drift and several competing reviewers.
- Hiring signal: ask a candidate to walk through how a skill's checklist evolved and to show their `learner.md`; real builders have version history and a file of failures.

## Links

- The issue links related episodes (Claude Code Team OS with Carl Vellotti, OpenClaw + Claude Code with Naman Pandey, Claude Code OS with Dave Killeen) and guides (context engineering, using Claude Code like a pro, practical AI agents for PMs, writing skills, PRD-to-prototype, evals); the email carried only tracking redirects, so open them from the [web version of the issue](https://www.news.aakashg.com/p/how-to-become-a-builder-pm). (not read: fetch limit)

## Packages and tools

- [n8n](https://github.com/n8n-io/n8n) — Visual workflow builder; recommended for learning agent architecture as visible nodes. · area: devops-infra
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used for the PRD reviewer skill and learner loop. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted personal agent reached through chat apps, run on a dedicated machine or VM. · area: ai-llm
- [Tavily](https://www.tavily.com/) — Search API added as an agent tool for current information. · area: ai-llm

## Worth learning next

- Build a learner loop around one of your own skills: log AI output versus your final edit, and propose checklist changes after repeated corrections.
- Rebuild the n8n contract-analyser flow in Node.js (chunking, embeddings, pgvector, eval against ground truth) to see each component in code.

## Source

- Issue on the web: https://www.news.aakashg.com/p/how-to-become-a-builder-pm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dad1f11839cf26)
