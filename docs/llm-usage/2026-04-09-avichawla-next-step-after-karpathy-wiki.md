---
title: "The Next Step After Karpathy's Wiki Idea"
source: "Daily Dose of Data Science"
date: 2026-04-09
topic: llm-usage
tags: [llm-wiki, knowledge-graph, agent-memory, agent-skills, claude-code, mcp]
link: "https://blog.dailydoseofds.com/p/the-next-step-after-karpathys-wiki"
gmail_thread: "19d6f241a3316e5d"
---

## Summary

Two parts. First, why Karpathy's "LLM Wiki" pattern (an LLM compiles sources into a persistent Markdown wiki with backlinks and an index) works for research but not for day-to-day work, and how Rowboat replaces the wiki of summaries with a knowledge graph of typed entities built from mail and meeting notes. Second, a list of 16 Claude Code skills and MCP servers for AI engineers, from structured dev workflows to security review and infra-config validation.

## Key takeaways

- A compiled wiki suits stable knowledge (concepts and their relations); work context (deadlines, plans, commitments) changes every conversation, so it needs a graph of typed entities, not summary pages.
- Rowboat stores each decision, commitment and deadline as its own Markdown file with backlinks to people and projects, so you can ask who decided what, when, and whether it changed.
- Scheduled background agents read what shifted in the graph overnight and write, for example, a daily briefing; you choose what runs and what gets written back.
- Local-first and model-agnostic: plain Markdown in an Obsidian vault, with Ollama, LM Studio or any hosted API as the model.
- Skills are more than prompts: they bundle instructions, templates, tool configs and validation loops; the best encode real practitioner knowledge (for example Sentry's security patches).
- Useful patterns from the list: plan in persistent files across sessions, capture repeated corrections as reusable commands, and run generate-then-validate loops for Terraform, Kubernetes, Docker and CI configs.

## Links

- [Rowboat](https://github.com/rowboatlabs/rowboat) — Open-source, local-first knowledge-graph assistant that ingests Gmail, Granola and Fireflies and runs background agents over the graph. (not read: fetch limit)

### 16 agent skills for AI engineers

- [Superpowers](https://github.com/obra/superpowers) — Skill set that makes Claude brainstorm, plan and test before coding. (not read: fetch limit)
- [InsForge](https://github.com/InsForge/InsForge) — Backend layer exposing auth, database, storage and functions through one agent-friendly API. (not read: fetch limit)
- [Bright Data Skills](https://github.com/brightdata/skills) — Teaches Claude to drive 60+ MCP tools for scraping and structured extraction. (not read: fetch limit)
- [Context7](https://github.com/upstash/context7) — MCP server that injects current, version-specific library docs into context. (not read: fetch limit)
- [Claude-Mem](https://github.com/thedotmack/claude-mem) — Plugin that records sessions and reinjects relevant context into later ones. (not read: fetch limit)
- [Everything Claude Code](https://github.com/affaan-m/everything-claude-code) — Curated skills and rules with compaction at logical breakpoints to save tokens. (not read: fetch limit)
- [Planning with Files](https://github.com/OthmanAdi/planning-with-files) — Persistent Markdown files for plans, progress and knowledge across sessions. (not read: fetch limit)
- [Sentry Security Review](https://github.com/getsentry/skills) — Security review skill distilled from years of Sentry patches and Django ORM pitfalls. (not read: fetch limit)
- [Frontend Design](https://github.com/anthropics/claude-quickstarts) — Anthropic skill for distinctive UI output instead of generic AI-looking pages. (not read: fetch limit)
- [Web Quality Skills](https://github.com/addyosmani/web-quality-skills) — Lighthouse and Core Web Vitals checks for performance, accessibility and SEO inside the agent loop. (not read: fetch limit)
- [n8n-MCP](https://github.com/czlonkowski/n8n-mcp) — MCP server with docs and schemas for all 1,396 n8n nodes. (not read: fetch limit)
- [Claude-Reflect](https://github.com/BayramAnnakov/claude-reflect) — Turns your repeated corrections into reusable commands, with human review. (not read: fetch limit)
- [cc-DevOps Skills](https://github.com/akin-ozer/cc-devops-skills) — Generate-and-validate loops for Terraform, Kubernetes, Docker and CI/CD configs. (not read: fetch limit)
- [Agent Sandbox](https://github.com/disler/agent-sandbox-skill) — Runs builds and tests in isolated E2B cloud sandboxes instead of local files. (not read: fetch limit)
- [Agile Workflow](https://github.com/levnikolaevich/claude-code-skills) — Agile delivery pipeline with parallel review by Codex and Gemini agents. (not read: fetch limit)
- [Claude Code Plugins+](https://github.com/jeremylongshore/claude-code-plugins-plus-skills) — Plugin directory with a CLI package manager for skills. (not read: fetch limit)

## Packages and tools

- [Rowboat](https://github.com/rowboatlabs/rowboat) — Local-first knowledge graph of work context with background agents · area: ai-llm
- [Superpowers](https://github.com/obra/superpowers) — Structured plan-test-build skill set for Claude Code · area: ai-llm
- [InsForge](https://github.com/InsForge/InsForge) — Agent-facing backend (auth, DB, storage, functions) · area: ai-llm
- [Context7](https://github.com/upstash/context7) — Live library docs over MCP · area: ai-llm
- [claude-mem](https://github.com/thedotmack/claude-mem) — Cross-session memory plugin for Claude Code · area: ai-llm
- [n8n-mcp](https://github.com/czlonkowski/n8n-mcp) — MCP server for n8n node docs and schemas · area: ai-llm
- [Obsidian](https://obsidian.md) — Markdown vault app Rowboat and the LLM Wiki build on · area: utilities
- [Ollama](https://github.com/ollama/ollama) — Run local models; one of Rowboat's model options · area: ai-llm
- [LM Studio](https://lmstudio.ai) — Desktop app for local models · area: ai-llm
- [E2B](https://github.com/e2b-dev/E2B) — Cloud sandboxes used by the Agent Sandbox skill · area: devops-infra
- [Lighthouse](https://github.com/GoogleChrome/lighthouse) — Web performance and quality audits · area: testing

## Worth learning next

- Model your own work memory as a graph (entities: people, decisions, commitments, deadlines) rather than summary docs; compare with event sourcing.
- Write a Claude Code skill for your Node.js repo that bundles conventions, templates and a validation step.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-next-step-after-karpathys-wiki
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6f241a3316e5d)
