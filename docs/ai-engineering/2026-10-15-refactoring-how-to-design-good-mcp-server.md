---
title: "How to Design a Good MCP Server"
source: "Refactoring"
date: 2026-10-15
topic: ai-engineering
tags: [mcp, tool-design, api-design, idempotency, error-handling]
link: "https://refactoring.fm/p/how-to-design-a-good-mcp-server"
---

## Summary

Luca Rossi argues that many MCP servers are weak because teams treat them as thin API wrappers, and lays out how to design them for an agent caller. Start from the handful of jobs users ask agents to do and design one tool or a short chain per job, rather than mapping every REST endpoint to a tool; Notion and Block both found the one-to-one mapping worked poorly. Treat tool names and descriptions as runtime instructions, expect the agent to improvise and retry, and make errors explain how to recover. Running an MCP server in production also means testing across several hosts, keeping up with fast protocol changes, and handling separate directory submissions, which affects whether to self-host or use a managed platform.

## Key takeaways

- Design tools around jobs ("file this bug with a repro and assignee"), aiming for tools that finish a job in one or two calls.
- Too fine-grained tools cost many LLM round trips; one giant tool gives brittle arguments and messy auth.
- Descriptions are read every turn: name tools the way users phrase requests, and state constraints, preconditions and when not to use the tool (Sentry's "NOT for logs, use search_logs" is the example).
- Expect improvised arguments and retries: use strict schemas, safe defaults, idempotency keys on writes and MCP tool annotations such as destructive or read-only hints.
- Errors should say what went wrong, why, and what to try next; log the most common agent errors to find confusing tool surfaces.
- Test golden prompts on several real hosts, because the same server can pass with one client and fail with another.
- The MCP spec has changed a lot (the 2026-07-28 revision removed sessions and the initialize handshake and changed auth), so assign an owner to keep servers current.

## Worth learning next

- Build a small MCP server in TypeScript for one backend workflow, with idempotency keys and recovery-oriented error messages, and test it from two different clients.
- Read the latest MCP spec revision, focusing on stateless requests and the auth changes.
