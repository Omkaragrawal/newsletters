---
title: "GitHub Universe, Frontier Week, and .NET Day"
source: "Microsoft.Source"
date: 2026-07-22
topic: llm-usage
tags: [github-copilot, token-costs, prompt-caching, vscode, mongodb]
link: ""
gmail_thread: "19f87cf180bcf52e"
---

## Summary

Microsoft's monthly developer newsletter. The useful parts are a new unified Developer Changelog for Azure, GitHub and developer tools, a VS Code write-up on cutting Copilot token use by up to 18% ahead of usage-based billing, guidance on measuring whether agent extensions help, and general availability of online MongoDB migration in the Azure DocumentDB VS Code extension. The rest is event and learning promotion (Frontier Transformation Week, a Microsoft IQ Python livestream, .NET Day, GitHub Universe on October 28-29).

## Key takeaways

- VS Code cut Copilot token usage by up to 18% with three levers that apply to any agent harness: prompt caching, loading tools on demand instead of sending every tool definition up front, and persistent WebSocket connections, each validated by A/B tests.
- With usage-based billing every token is a cost line, so measure whether an agent extension improves results before keeping it in context.
- The Azure DocumentDB migration extension now supports online MongoDB migration from VS Code, assessing what to move while the app keeps running with near-zero downtime.
- Microsoft's Developer Changelog is one filterable feed of Azure, GitHub and developer-tool updates, sortable by launched, preview or in development.

## Links

- [Microsoft Developer Changelog](https://developer.microsoft.com/changelog) — Unified, filterable release-notes feed for Azure, GitHub and developer tools. (not read: fetch limit)
- [Improving token efficiency in GitHub Copilot](https://code.visualstudio.com/blogs/2026/06/17/improving-token-efficiency-in-github-copilot) — VS Code team on prompt caching, on-demand tool loading and WebSockets cutting Copilot tokens by up to 18%. (not read: fetch limit)
- [Optimize AI credit usage in VS Code](https://code.visualstudio.com/docs/copilot/guides/optimize-usage) — Docs on controlling and measuring agent usage and extensions in VS Code. (not read: fetch limit)
- [Azure DocumentDB migration extension: online migration GA](https://devblogs.microsoft.com/documentdb/azure-documentdb-migration-extension-for-vs-code-online-migration-is-now-generally-available/) — Assess and migrate MongoDB data from VS Code with near-zero downtime. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant in VS Code; token use cut by up to 18%, and code review customisable via repo instructions. · area: ai-llm
- [Azure DocumentDB migration extension](https://devblogs.microsoft.com/documentdb/) — VS Code extension for assessing and migrating MongoDB workloads, now with online migration. · area: databases-orms
- [Microsoft Foundry](https://ai.azure.com/) — Azure platform for building long-running agents with triggers, state and file access. · area: ai-llm

## Worth learning next

- Apply the same token levers (prompt caching, lazy tool loading) to your own LLM-backed Node.js service and measure cost per request.
- Online (change-stream based) MongoDB migration patterns for near-zero downtime cutovers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f87cf180bcf52e)
