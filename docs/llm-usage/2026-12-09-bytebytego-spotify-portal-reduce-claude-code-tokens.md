---
title: "How Spotify Used Portal to Reduce Claude Code Tokens by 90%"
source: "ByteByteGo"
date: 2026-12-09
topic: llm-usage
tags: [claude-code, token-optimization, model-routing, hooks, coding-agents]
link: "https://blog.bytebytego.com/p/how-spotify-used-portal-to-reduce"
---

## Summary

Spotify kept Claude as the main coding agent but delegated bulk reading and repetitive code generation to a cheaper worker model through named "modes" in its Backstage-based Portal. A Claude Code plugin (Shunt) uses hooks to block large file reads and redirect Claude to a bulk-reader script, plus a code-writer script that writes generated files straight to disk. On a 162K-line Java monorepo this cut Claude tokens by about 90% in bulk-read scenarios, with clear limits on what should be delegated.

## Key takeaways

- Token use reflects volume of text, not difficulty: reading many files to answer a short question, or emitting repetitive config, burns tokens on easy work.
- Route within a session: Claude asks the worker a narrow question about given file paths and gets a compact structured answer; the raw source never enters Claude's context.
- The code-writer takes a spec plus a reference file (for import style, fixtures, conventions) and writes output directly to the target path, so Claude never generates or ingests it.
- Instructions in CLAUDE.md were ignored too often; a PreToolUse hook that denies full reads over a threshold (default 350 lines) with a reason, while allowing offset/limit reads, made routing reliable. Scripts do the integration, skills explain usage.
- Results: one large file 33,684 to 5,737 Claude tokens; source plus test 75,990 to 4,148. Total cost still includes the worker's tokens.
- Limits: summaries are lossy and worker line numbers unreliable, so re-read exact code before editing; the worker missed a thread-safety bug, so keep debugging, architecture and safety-critical code with the main model; delegation adds latency.

## Worth learning next

- Writing Claude Code hooks (PreToolUse) and skills to enforce your own context-saving workflows.
- Model routing and prompt caching strategies to cut LLM cost in agent pipelines.
