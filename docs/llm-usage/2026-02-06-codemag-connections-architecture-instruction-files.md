---
title: "CODE Connections: New March AI-assisted dev class + Houston Fabric event + upcoming webinars"
source: "CODE Magazine"
date: 2026-02-06
topic: llm-usage
tags: [agent-instructions, ai-assisted-development, cqrs, vector-search, supply-chain-security, agent-security]
link: ""
gmail_thread: "19c33f7f5167c43b"
---

## Summary

The February CODE Connections is mostly a calendar: a March run of CODE's five-day AI-assisted legacy (brownfield) development course, a free Microsoft Fabric day and an executive AI breakfast in Houston, and webinars on securing Fabric's OneLake and on AI-generated code in regulated industries. The substance is in two CODE blog posts and three "Worth your time" items: John Miller's part 4 on architecture instruction files that keep coding agents consistent when generating a CQRS design, Ginger Grant asking whether enterprises still need a separate database, SQL Server 2025's built-in vectors and semantic search, the security risk of the Clawdbot (Moltbot) assistant, and the hijack of Notepad++'s update channel.

## Key takeaways

- Write architecture rules for a coding agent as instruction files (how commands, queries, handlers and layers are laid out in a CQRS design) so every generated slice follows the same structure, instead of restating the architecture in each prompt.
- SQL Server 2025 brings embeddings into the database: functions such as `AI_GENERATE_EMBEDDINGS()` and `VECTOR_SEARCH()` run semantic search in T-SQL, and the database can call OpenAI or Ollama models with stored credentials, so data can stay on-premises.
- An open-source agent that can act on your machine (Clawdbot, later Moltbot) is powerful but carries a large attack surface; treat its permissions like any privileged service account.
- Notepad++'s update channel was hijacked from June 2025 and may have served malicious updates until the fix in December 2025, a supply-chain reminder that auto-updaters of trusted tools are a target.
- The issue's closing line sums up its stance: prompt engineering is becoming part of software engineering rather than replacing it.

## Links

### Inside CODE

- [Do I Need a Database Anymore?](https://www.codemag.com/Blog/fabric-intelligence/Do-I-Need-Database-Anymore) — Ginger Grant, a Microsoft MVP, on newer tools that let enterprises rethink how they store and query data, and whether a classic database is still required. (not read: fetch limit)
- [AI-Assisted Greenfield Software Development, Part 4: Architecture Prompts and Instructions](https://codemag.com/Blog/AIPractitioner/AIAGSD4) — John Miller shows how to create architecture instruction files that keep AI agents on track when they generate code for a CQRS implementation. (not read: fetch limit)

### Worth your time

The three external items (SQL Server semantic search, Clawdbot security, the Notepad++ hijack) came only as tracked links that could not be resolved, so they are summarised in the takeaways above.

## Packages and tools

- [SQL Server 2025](https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2025) — Adds a native vector type, embedding generation and vector search in T-SQL · area: databases-orms
- [Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/) — Microsoft's analytics and lakehouse platform (OneLake), subject of the Houston event and a webinar · area: databases-orms
- [Ollama](https://github.com/ollama/ollama) — Local model runner that SQL Server 2025 can call for embeddings · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — Coding assistant taught in CODE's AI-assisted legacy development course · area: ai-llm
- [Notepad++](https://github.com/notepad-plus-plus/notepad-plus-plus) — Windows text editor whose update mechanism was hijacked in 2025 · area: security

## Worth learning next

- Write a project instruction file for your Node.js services that fixes the folder layout, error handling and messaging patterns, and see whether agent output gets more consistent.
- Compare in-database vector search (SQL Server 2025, pgvector) with a separate vector store for a RAG feature: latency, ops cost and data residency.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c33f7f5167c43b)
