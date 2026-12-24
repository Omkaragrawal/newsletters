---
title: "memory problem?"
source: "Staying Ahead"
date: 2026-03-30
topic: llm-usage
tags: [agent-memory, claude-md, claude-code, mcp, context-engineering]
link: "https://www.stayingahead.com/p/memory-problem"
gmail_thread: "19d3ecebe6e8012b"
---

## Summary

Vaibhav Sisinty on why Claude Code, Cursor and Copilot forget everything between sessions (the model is stateless; only the context you hand it at startup survives) and four ways to fix it: a well-kept CLAUDE.md hierarchy, memory MCP servers, the Supermemory Claude Code plugin with automatic capture and injection, and a self-hosted two-tier memory built on Claude Code hooks. All of them do the same thing underneath: write session knowledge to disk and re-inject it next time.

## Key takeaways

- Keep CLAUDE.md under about 200 lines with the most important rules first; long files cost context and reduce adherence. Use the hierarchy: `~/.claude/CLAUDE.md` (global), project `CLAUDE.md` (shared via git), `CLAUDE.local.md` (personal, gitignored) and `.claude/rules/*.md` scoped by path globs.
- Claude Code's auto memory writes notes about your corrections into a memory folder (`/memory` to view/edit); its `MEMORY.md` index loads only the first 200 lines or 25KB at session start.
- Memory MCP servers persist facts and decisions, but the model decides when to query them, so a lookup at session start can't be forced; plugins and hooks fix this by injecting context on start.
- A hooks-based design (Stop, PreCompact, SessionEnd) can extract learnings with a cheap model (claimed ~$0.001 per extraction, $0.05-0.10 a day) and keep a short auto-generated CLAUDE.md tier plus a searchable full store.
- Sensible default: an opinionated CLAUDE.md for static conventions plus one dynamic memory tool, chosen by need (team sharing, local-only, or structured queries). Third-party memory means sending session data outside, so check data policy for proprietary code.
- Treat benchmark claims like Supermemory's ~99% LongMemEval with caution: it came from an experimental flow, and real multi-topic sessions are messier.

## Links

- [Claude Code memory docs](https://code.claude.com/docs/en/memory) — Explains CLAUDE.md files (or AGENTS.md) you write versus auto memory Claude writes itself, path-scoped rules in `.claude/rules/`, a target of under 200 lines per CLAUDE.md, and the 200-line/25KB load limit on the auto-memory `MEMORY.md` index.
- [supermemoryai/claude-supermemory](https://github.com/supermemoryai/claude-supermemory) — Claude Code plugin that injects a user profile at session start, auto-captures conversation turns at session end by configurable signal keywords, and shares a per-repo team memory namespace (`repoContainerTag`); needs a paid plan. (not read: fetch limit)
- [alioshr/memory-bank-mcp](https://github.com/alioshr/memory-bank-mcp) — Local, free MCP server giving the agent a per-project file store for architectural decisions and conventions, set up with one npx command. (not read: fetch limit)
- [shaneholloman/mcp-knowledge-graph](https://github.com/shaneholloman/mcp-knowledge-graph) — MCP memory that stores entities and relationships as a graph, better suited to cross-project preferences than flat notes. (not read: fetch limit)
- [doobidoo/mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) — Local memory server with vector search for semantic recall across Claude Desktop, OpenCode and Gemini CLI, plus a tool that harvests learnings from Claude Code transcripts. (not read: fetch limit)
- [MCP reference memory server](https://github.com/modelcontextprotocol/servers/tree/main/src/memory) — The official reference knowledge-graph memory server, shown as the base for the tiered hooks-based approach. (not read: fetch limit)
- [Claude Code issue #14227 ("goldfish memory")](https://github.com/anthropics/claude-code/issues/14227) — User complaints that they must re-explain their architecture every day because sessions don't keep memory. (not read: fetch limit)
- [Dhravya Shah's post on the LongMemEval result](https://x.com/DhravyaShah/status/2035517012647272689) — The ~99% benchmark claim the author treats sceptically. (not read: failed)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/memory) — Coding agent with CLAUDE.md hierarchy and auto memory (v2.1.59+) · area: ai-llm
- [claude-supermemory](https://github.com/supermemoryai/claude-supermemory) — Plugin for automatic memory capture and injection with team namespaces · area: ai-llm
- [@allpepper/memory-bank-mcp](https://www.npmjs.com/package/@allpepper/memory-bank-mcp) — File-based per-project memory MCP server · area: ai-llm
- [mcp-knowledge-graph](https://github.com/shaneholloman/mcp-knowledge-graph) — Entity/relationship memory MCP server · area: ai-llm
- [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) — Local vector-search memory service for agents · area: ai-llm

## Worth learning next

- Rewrite your main backend repo's CLAUDE.md to under 200 lines (stack, commands, conventions, decisions and why) and move area-specific rules into `.claude/rules/`.
- Try a Claude Code hook (PreCompact or SessionEnd) that appends learnings to a file, to see how hooks fit into agent workflows.

## Source

- Issue on the web: https://www.stayingahead.com/p/memory-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d3ecebe6e8012b)
