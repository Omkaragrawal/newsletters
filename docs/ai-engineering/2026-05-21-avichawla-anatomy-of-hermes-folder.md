---
title: "The Anatomy of ~/.hermes Folder"
source: "Daily Dose of Data Science"
date: 2026-05-21
topic: ai-engineering
tags: [agent-memory, agent-skills, agent-architecture, mcp, knowledge-graph]
link: "https://blog.dailydoseofds.com/p/the-anatomy-of-hermes-folder"
gmail_thread: "19e476e2944aff74"
---

## Summary

A short tour of the `~/.hermes` directory that holds everything the open-source Hermes agent knows, remembers and can do: configuration and secrets, an identity file, tiny memory files, skills, runtime state, cron jobs, and extension and log folders. The lead item describes a self-hosted, MCP-served memory layer built on a real-time knowledge graph that several AI apps (Cursor, Claude Desktop) can share.

## Key takeaways

- Keep an agent's state in plain, inspectable files with clear roles: `config.yaml` for non-secret settings (model, terminal backend, tools, MCP servers), a separate env file and `auth.json` for API keys and OAuth tokens, and `SOUL.md` for identity, which loads first in the system prompt.
- Hermes keeps long-term memory deliberately tiny: `MEMORY.md` (about 2,200 characters of conventions, tool quirks and lessons) and `USER.md` (about 1,375 characters of user profile) are injected as frozen snapshots at session start, and the agent consolidates them (merge, dedupe, keep only dense entries) when they fill up.
- Deeper recall lives in a SQLite `state.db` with FTS5 full-text indexing, a cheap second memory tier that needs no vector store.
- Each skill is a folder with `SKILL.md` (the procedure), `references/` (docs to read) and `scripts/` (helpers); skills come bundled, from a hub, or are written by the agent itself during sessions.
- Scheduling is built in: jobs in `cron/jobs.json`, a gateway daemon that ticks every 60 seconds and runs due jobs in isolated sessions, with schedules written in plain English.
- A shared memory layer for many AI clients can be built from Graphiti (temporal knowledge graph) on Neo4j, exposed through a self-hosted MCP server in Docker.

## Links

- [Hermes Agent Masterclass](https://blog.dailydoseofds.com/p/hermes-agent-masterclass) — The newsletter's earlier long-form guide to Hermes (architecture, layered memory, self-evolving skills, GEPA optimisation, multiple specialised agents), matching the deep dive this post points to; the email's own link is a redirect. (not read: fetch limit)

## Packages and tools

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source self-improving agent whose whole state lives in `~/.hermes` · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Real-time temporal knowledge graph library used as a shared agent memory layer · area: ai-llm
- [Neo4j](https://github.com/neo4j/neo4j) — Graph database that stores the knowledge graph · area: databases-orms
- [Docker](https://www.docker.com/) — Used to self-host the memory MCP server · area: devops-infra

## Worth learning next

- Sketch a file layout for your own agent (identity, small capped memory, skills, scheduled jobs) and decide what goes in files versus a database.
- Try SQLite FTS5 as a lightweight recall store before reaching for a vector database.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-anatomy-of-hermes-folder
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e476e2944aff74)
