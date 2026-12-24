---
title: "Microsoft Build's Session Scheduler is live. Plus, .NET 11 Preview 4"
source: "Microsoft.Source"
date: 2026-05-20
topic: backend-apis
tags: [dotnet, github-copilot, coding-agents, mcp, postgres, digest]
link: ""
gmail_thread: "19e435694b5bb869"
---

## Summary

Microsoft's monthly developer digest ahead of Build (June 2-3). The useful items are .NET 11 Preview 4 (C# 15 and Blazor performance work, .NET MAUI now on CoreCLR by default for Android, iOS and Mac Catalyst), the Awesome GitHub Copilot catalogue becoming a searchable website, a side-by-side video of Codex and Opus solving the same task in Copilot CLI, a podcast on why agentic AI is renewing interest in Postgres, new Azure and VS Code agent-first learning content, and the Microsoft Work IQ repo showing how its CLI and MCP server connect agents to Microsoft 365 data. Event, hackathon and course listings are left out. Every link in the mail is a tracking redirect, so the pages below were found by title.

## Key takeaways

- .NET MAUI switching to CoreCLR by default on mobile and Mac Catalyst means one runtime across server and client .NET, rather than the separate Mono runtime.
- Agentic AI is pushing teams back toward Postgres: ease of adoption, the open-source extension ecosystem and keeping data context close to the agent matter more than niche database features.
- Comparing two coding models on the same task in the same harness (here Codex and Opus in Copilot CLI) shows differences in decomposition and edge-case handling that benchmarks hide; it is a cheap evaluation method for your own codebase.
- Microsoft's Work IQ exposes Microsoft 365 data to agents through both a CLI and an MCP server, the same two-surface pattern many tools now use for agent access.

## Links

- [.NET 11 Preview 4](https://devblogs.microsoft.com/dotnet/dotnet-11-preview-4/) — Fourth preview of .NET 11 with C# 15, Blazor and runtime improvements and MAUI on CoreCLR by default. (not read: fetch limit)
- [Awesome GitHub Copilot just got a website, a learning hub and plugins](https://developer.microsoft.com/blog/awesome-github-copilot-just-got-a-website-and-a-learning-hub-and-plugins/) — Announcement of the searchable site that gathers community plugins, agents, workflows and learning resources from the Awesome GitHub Copilot repo. (not read: fetch limit)
- [Microsoft Work IQ repository](https://github.com/microsoft/work-iq) — Source for the Work IQ CLI and MCP server that let AI agents query Microsoft 365 data. (not read: fetch limit)

## Packages and tools

- [Awesome GitHub Copilot](https://awesome-copilot.github.com/) — Searchable catalogue of Copilot plugins, custom agents, skills and workflows · area: ai-llm
- [Microsoft Work IQ](https://github.com/microsoft/work-iq) — CLI and MCP server connecting agents to Microsoft 365 data · area: ai-llm
- [GitHub Copilot CLI](https://docs.github.com/en/copilot) — Copilot's terminal agent, where models such as Codex and Opus can be compared on one task · area: ai-llm

## Worth learning next

- Run two coding models on the same real task in one harness and compare plans, edge cases and diffs before choosing a default.
- Review what Postgres extensions (pgvector, full-text search) can replace in an agent-backed Node.js service before adding another datastore.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e435694b5bb869)
