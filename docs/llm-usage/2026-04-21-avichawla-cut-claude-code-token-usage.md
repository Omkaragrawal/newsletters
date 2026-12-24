---
title: "How We Cut Our Claude Code Token Usage 2.8x!"
source: "Daily Dose of Data Science"
date: 2026-04-21
topic: llm-usage
tags: [claude-code, context-engineering, mcp, agent-costs, agent-skills, supabase]
link: "https://blog.dailydoseofds.com/p/how-we-cut-our-claude-code-token"
gmail_thread: "19daca05163d82e6"
---

## Summary

A sponsored comparison (InsForge) that makes a useful general point: the backend an agent talks to is part of its context window. Building the same RAG app ("DocuRAG": Google OAuth, PDF upload, pgvector, GPT-4o answers) with Claude Code on Supabase's MCP server took 10.4M tokens and $9.21 across 12 user messages, versus 3.7M tokens and $2.81 with one message on InsForge's skills + CLI + MCP setup. The post breaks down why: oversized doc retrieval, fragmented state discovery and unstructured errors that trigger costly retry loops.

## Key takeaways

- A smarter model can cost more on a poorly exposed backend: in MCPMark V2, moving from Sonnet 4.5 to 4.6 raised Supabase MCP token use on 21 database tasks from 11.6M to 17.9M, because the stronger model explores and retries more when context is missing.
- Three token sinks compound: doc search that returns a whole domain's schema (5-10x more than needed), no single call that describes the whole backend state, and raw errors with no hint of where the rejection happened.
- Every retry re-sends the growing conversation, so an 8-round debug loop (here a platform `verify_jwt` gate rejecting tokens before the function ran) dominated the Supabase session's cost.
- Split context by how it changes: skills with progressive disclosure for static knowledge (~70-150 tokens of metadata each until used), a CLI with `--json`, `-y` and semantic exit codes for actions, and MCP only for live state such as a single ~500-token "backend metadata" call.
- Narrowly scoped skills beat one broad skill that triggers on everything; four InsForge skills cost ~714 tokens at session start.

## Links

- [InsForge on GitHub](https://github.com/InsForge/InsForge) — Open-source (Apache 2.0) backend for coding agents: Postgres with pgvector, auth, S3-compatible storage, edge functions, an AI model gateway and site deployment, self-hostable with Docker or as a cloud service.

## Packages and tools

- [InsForge](https://github.com/InsForge/InsForge) — Agent-oriented backend platform; the post's sponsor and the low-token setup. · area: devops-infra
- [@insforge/cli](https://www.npmjs.com/package/@insforge/cli) — CLI with JSON output for metadata, DB queries, functions, storage and deployments. · area: cli-terminal
- [Supabase](https://github.com/supabase/supabase) — Postgres backend platform whose MCP server is the comparison baseline. · area: databases-orms
- [@supabase/ssr](https://www.npmjs.com/package/@supabase/ssr) — Server-side auth helpers for Next.js; the agent had to switch to it after using a browser-only client. · area: security
- [skills](https://www.npmjs.com/package/skills) — `npx skills add` installer for agent skill packs. · area: ai-llm
- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector similarity extension used for the RAG chunks. · area: databases-orms
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used for both builds. · area: ai-llm

## Worth learning next

- Audit an MCP server you use for oversized tool responses and add a single "describe current state" tool.
- Design CLI and API errors for agents: say which layer rejected a request (gateway, auth, app) so retries go to the right place.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-we-cut-our-claude-code-token
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19daca05163d82e6)
