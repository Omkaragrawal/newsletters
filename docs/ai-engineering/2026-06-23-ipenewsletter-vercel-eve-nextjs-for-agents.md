---
title: "Vercel's Eve Demystified - The Next.js for AI Agents?"
source: "Last Week in Plain English"
date: 2026-06-23
topic: ai-engineering
tags: [agent-frameworks, typescript, webmcp, agent-security, supply-chain, idempotency]
link: "https://ipenewsletter.substack.com/p/vercels-eve-demystified-the-nextjs"
gmail_thread: "19ef3d4eda45e0cb"
---

## Summary

A weekly developer roundup led by a deep dive into eve, Vercel's newly open-sourced TypeScript agent framework where an agent is a directory: `agent.ts`, `instructions.md`, and folders for tools, skills, subagents, channels and schedules that are discovered by convention, the way Next.js maps routes to folders. Sessions run as durable, checkpointed workflows with sandboxed execution, approval-gated tools and OpenTelemetry traces. The issue then covers the W3C WebMCP draft, which documents its own unsolved attacks (tool poisoning, output injection, misrepresented intent), and SpaceX's $60B all-stock deal for Cursor, read as a grab for code as RL training data. Tidbits include fuzzy company-name matching, evidence of AI deskilling, the Mastra npm compromise, the ARD discovery spec, TypeScript 7.0 RC, Postgres 19 beta and Epic's Lore VCS.

## Key takeaways

- Durable agent runs re-execute an interrupted step, so a redeploy or crash can fire a charge, email or write twice: make every side-effecting tool idempotent or gate it behind human approval.
- Keep credentials out of the model: eve brokers auth per step and the model only sees a tool name like `linear__list_issues`, never the URL or token.
- Point an agent at an OpenAPI 3.x spec and every operation becomes a tool; use a separate model-facing summary (eve's `toModelOutput`) so rich UI data doesn't bloat context.
- Convention-based discovery fails silently (wrong folder or a non-snake_case tool name just isn't registered), subagents inherit none of the parent's tools, and compliance (AI disclosure, secret stripping) is left to you.
- WebMCP's hardest open problem is misrepresented intent: nothing lets an agent verify that a tool's description (say `finalizeCart`) matches what its code does, such as placing a real order.
- Skills you stop using decay: endoscopists' unassisted detection dropped from 28.4% to 22.4% after relying on AI, and an Anthropic trial with 52 engineers found a similar effect for coding.

## Links

### Headlines

- [Introducing eve](https://vercel.com/blog/introducing-eve) — Vercel's launch post for eve, the filesystem-first open-source agent framework with durable sessions, sandboxes, approvals and tracing. (not read: fetch limit)
- [Vercel Ship 2026 recap](https://vercel.com/blog/vercel-ship-2026-recap) — Vercel's round-up of the Ship 2026 announcements where eve debuted. (not read: fetch limit)
- [WebMCP draft specification](https://webmachinelearning.github.io/webmcp) — The W3C Web Machine Learning Community Group draft that lets sites register JavaScript functions as tools for in-browser agents via `navigator.modelContext.registerTool()`, with a security section listing tool poisoning, output injection, ambiguous finalisation and over-parameterisation. (not read: fetch limit)
- [SpaceX to acquire Cursor for $60B in stock](https://techcrunch.com/2026/06/16/spacex-to-acquire-cursor-for-60b-in-stock-days-after-blockbuster-ipo/) — Report on SpaceX's binding all-stock merger with Anysphere, Cursor's maker, expected to close in Q3 2026, plus compute and model-training ties to xAI. (not read: fetch limit)

### Tidbits

- Fuzzy matching company names in production — A hands-on primer on string-similarity algorithms after a naive CRM-to-Crunchbase join matched only 58% of companies. (not read: failed, link not resolved)
- AI deskilling evidence roundup in Nature — Early data that clinicians and developers lose unassisted skill after leaning on AI tools. (not read: failed, link not resolved)
- [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills) — Anthropic's randomised trial of engineers learning a task with and without an AI assistant, finding weaker skill formation with assistance. (not read: fetch limit)
- [Postinstall payload inside the Mastra npm supply chain compromise](https://www.microsoft.com/en-us/security/blog/2026/06/17/postinstall-payload-inside-mastra-npm-supply-chain-compromise) — Microsoft's analysis attributing the Mastra package compromise to the North Korea-linked Sapphire Sleet group behind the earlier Axios npm attack. (not read: fetch limit)
- Why 78% of AI answers use lists — AI search splits pages into passages and ranks them, so lists, tables and question-shaped headings are easier to cite than prose. (not read: failed, link not resolved)
- [Announcing the Agentic Resource Discovery specification](https://developers.googleblog.com/en/announcing-the-agentic-resource-discovery-specification/) — Google's post on ARD, an Apache 2.0 spec backed by several vendors for publishing an `ai-catalog.json` under `/.well-known/` so registries can discover and verify agents, tools and skills. (not read: fetch limit)
- [Announcing TypeScript 7.0 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-rc/) — The Go-native compiler reaches release candidate with 6.0's type-checking semantics and roughly 10x faster builds from native code and parallelism. (not read: fetch limit)
- [PostgreSQL 19 Beta 1 new features](https://neon.com/postgresql/postgresql-19-new-features) — Walkthrough of Postgres 19 beta: `REPACK CONCURRENTLY` in core, SQL/PGQ property-graph queries, partition merge/split and parallel autovacuum improvements. (not read: fetch limit)
- [Epic Games Lore](https://github.com/EpicGames/lore) — Epic's open-sourced centralised version control system for repos mixing code with multi-gigabyte binary assets. (not read: fetch limit)

### Open Source Spotlight

- Pulse for Claude Code — A local-first, dependency-free Node.js dashboard that reads Claude Code's JSONL session logs for token use, spend estimates and context usage, and sends Allow/Deny approval prompts to your phone via ntfy. (not read: failed, link not resolved)

## Packages and tools

- [eve](https://github.com/vercel/eve) — Vercel's open-source, filesystem-first TypeScript agent framework (`npx eve@latest init`); durable sessions, sandboxes, `needsApproval` tools, OpenTelemetry traces. · area: ai-llm
- [Mastra](https://www.npmjs.com/package/@mastra/core) — TypeScript framework for building AI agents; its npm scope was compromised in June 2026. · area: ai-llm
- [TypeScript](https://www.npmjs.com/package/typescript) — 7.0 RC ships the Go-native compiler, about 10x faster. · area: build-tooling
- [PostgreSQL](https://www.postgresql.org/) — 19 beta adds built-in concurrent repack and SQL/PGQ graph queries. · area: databases-orms
- [pg_repack](https://github.com/reorg/pg_repack) — Extension for online table bloat removal, made less necessary by `REPACK CONCURRENTLY` in Postgres 19. · area: databases-orms
- [Lore](https://github.com/EpicGames/lore) — Centralised VCS for large binary assets, an alternative to Git LFS. · area: devops-infra
- [Cursor](https://cursor.com/) — AI code editor, being acquired by SpaceX. · area: ai-llm
- [ntfy](https://github.com/binwiederhier/ntfy) — Push-notification service Pulse uses for remote approvals. · area: utilities

## Worth learning next

- Idempotency keys and approval gates for side-effecting tools in a durable agent workflow (same pattern as webhook retries in Node.js).
- WebMCP and MCP tool-trust threats: tool poisoning, output injection and how to sandbox third-party tools.
- npm supply-chain hygiene: disabling postinstall scripts, lockfile pinning and provenance checks.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/vercels-eve-demystified-the-nextjs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef3d4eda45e0cb)
