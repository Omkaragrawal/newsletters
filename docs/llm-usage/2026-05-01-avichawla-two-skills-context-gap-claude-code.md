---
title: "Two Skills to Fix the Context Gap in Claude Code"
source: "Daily Dose of Data Science"
date: 2026-05-01
topic: llm-usage
tags: [claude-code, agent-skills, context-engineering, web-scraping, rag]
link: "https://blog.dailydoseofds.com/p/two-skills-to-fix-the-context-gap"
gmail_thread: "19de031d2009cee8"
---

## Summary

The issue names two context gaps in Claude Code that a better CLAUDE.md cannot fix. Web content: `web_fetch` returns a small-model summary with a 125-character quote limit, and `curl` gets blocked by anti-bot sites, cannot render JavaScript apps and truncates around 100 KB. Backend state: through MCP, an agent pieces together a backend like Supabase from many partial calls, cannot query auth config, and cannot tell platform errors from code errors, so it loops on retries. The proposed fixes are installing Bright Data's scraping skills and InsForge's backend skills plus CLI, shown by building a Google Docs clone from a 10-hour YouTube tutorial in one prompt. A second section explains Blockify, a preprocessing step that rewrites RAG chunks into deduplicated, metadata-rich "IdeaBlocks".

## Key takeaways

- Agent built-in fetch tools are lossy by design (summarised by a smaller model, quote limits, ~100 KB truncation), so extracting a full tutorial or spec needs a real scraping tool with fallbacks: native fetch → curl → headless browser → proxy network.
- Structured extractors that return JSON fields (prices, reviews, profiles, posts) save the agent from parsing raw HTML and spending tokens on it.
- Backend context matters as much as code context: in the authors' test the same RAG app took 10.4M tokens and 10 manual fixes on Supabase via MCP, versus 3.7M tokens and no errors on InsForge, because error messages and config were legible to the agent.
- Skills are cheap to keep loaded: InsForge's four skills cost about 714 tokens of metadata at session start.
- Any web content (a tutorial, a Reddit or HN thread, a competitor page) can become a build spec once the agent can scrape it fully.
- Naive RAG chunks carry no version or authority, so an outdated draft and the current version look the same to retrieval; Blockify fixes this before indexing by splitting on natural breaks, turning each segment into a 2-3 sentence unit with a generated question/answer and metadata (entity, version, clearance), then merging duplicates.
- Reported Blockify numbers: corpus shrinks to about 2.5% of original size with 99% factual integrity, tokens per query drop from about 1.5k to 500, and vector relevance improves 2.3x; it slots into LangChain or LlamaIndex as the text splitter.

## Links

- [Bright Data skills](https://github.com/brightdata/skills) — Open-source Claude Code skills for scraping with escalating fallbacks, search, structured data feeds for 40+ platforms and the `bdata` CLI; installed with `npx skills add brightdata/skills`. (not read: fetch limit)
- [InsForge](https://github.com/InsForge/InsForge) — Apache-2.0 backend platform for agents with skills (SDK patterns, CLI, debug, integrations) and a CLI linked to a project, covering auth, database with RLS, storage, edge functions and a model gateway. (not read: fetch limit)
- [Blockify](https://github.com/iternal-technologies-partners/blockify-agentic-data-optimization) — Open-source RAG preprocessing engine with Ingest and Distill models that produce deduplicated IdeaBlocks; includes a Claude Code skill and an OpenVINO build for Intel Xeon. (not read: fetch limit)

## Packages and tools

- [Bright Data skills](https://github.com/brightdata/skills) — Scraping, search and structured-extraction skills for coding agents. · area: ai-llm
- [InsForge](https://github.com/InsForge/InsForge) — Agent-oriented backend (auth, Postgres with RLS, storage, functions, model gateway) with skills and CLI. · area: devops-infra
- [@insforge/cli](https://www.npmjs.com/package/@insforge/cli) — CLI that links an agent's workspace to an InsForge project. · area: cli-terminal
- [skills](https://www.npmjs.com/package/skills) — CLI used as `npx skills add <repo>` to install agent skills. · area: cli-terminal
- [Supabase](https://supabase.com/) — Postgres backend platform used as the comparison through its MCP server. · area: databases-orms
- [Blockify](https://github.com/iternal-technologies-partners/blockify-agentic-data-optimization) — Data-layer preprocessing that turns documents into deduplicated, metadata-tagged knowledge units for RAG. · area: ai-llm
- [LangChain](https://www.npmjs.com/package/langchain) — LLM framework whose text splitter Blockify can replace. · area: ai-llm
- [LlamaIndex](https://www.llamaindex.ai/) — RAG framework whose NodeParser Blockify can replace. · area: ai-llm
- [Milvus](https://milvus.io/) — Vector database Blockify integrates with. · area: databases-orms

## Worth learning next

- Making your own backend's errors and config legible to agents (clear error classes, a CLI that reports state), the same lesson applied to the APIs you build.
- Versioning and authority metadata on RAG chunks, so retrieval can prefer the latest approved document.
- Writing a small Claude Code skill for a repetitive task in your stack.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/two-skills-to-fix-the-context-gap
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de031d2009cee8)
