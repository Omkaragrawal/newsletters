---
title: "GitHub Dev Days, .NET 11 Preview 7, WinApp VS Code extension"
source: "Microsoft.Source"
date: 2026-08-19
topic: ai-engineering
tags: [embeddings, change-data-capture, github-copilot, dotnet, postgresql, vscode]
link: ""
gmail_thread: "1a018082480a586a"
---

## Summary

Microsoft's monthly developer digest. The useful items are .NET 11 Preview 7, OmniVec (an open-source platform that keeps embeddings in sync with operational data), a visual manifest editor in the WinApp VS Code extension, the Awesome GitHub Copilot website, VS Code Learn's first agentic development courses, Foundry Toolkit labs and the POSETTE 2026 Postgres talks. The rest is event listings (GitHub Universe, GitHub Dev Days, MCP Live, Microsoft Ignite, FabCon and SQLCon).

## Key takeaways

- Keeping vectors fresh is a pipeline problem: OmniVec reads a source's change feed (such as Cosmos DB), queues changed records, and has scalable workers call the embedding model and write vectors to the destination; each pipeline is source + model + destination, deployed in your own subscription. The same CDC-plus-queue pattern works with Postgres or Mongo change streams and Kafka.
- .NET 11 Preview 7 makes the NativeAOT-compiled `dotnet` CLI and the MSBuild server the defaults (faster tool start-up), and adds decimal floating-point types, HTTP request compression, ZIP password support and labelled break/continue in C#.
- VS Code Learn's agent courses cover customising agents with instructions, skills and hooks, extending them with MCP servers, and building hosted agents.
- POSETTE 2026's 44 Postgres talks are free on YouTube, including a Postgres 19 hackers panel and internals sessions.

## Links

- [Awesome GitHub Copilot](https://awesome-copilot.github.com/) — Community library of Copilot agents, instructions, skills, plugins and extensions, with a learning hub of guides and workshops.
- [.NET 11 Preview 7](https://devblogs.microsoft.com/dotnet/dotnet-11-preview-7/) — Adds decimal floating-point and generic complex number types, HTTP request compression, ZIP passwords, labelled break/continue in C#, a NativeAOT CLI and MSBuild server by default, MAUI XAML hot reload and automatic pausing of idle Blazor circuits.
- [Introducing OmniVec](https://devblogs.microsoft.com/cosmosdb/introducing-omnivec-an-open-source-embedding-platform-for-ai-apps-on-azure/) — An open-source embedding pipeline platform: it tracks source changes through a change feed, queues records needing new embeddings and uses workers to embed and write vectors.
- [New visual manifest editor in the WinApp VS Code extension](https://devblogs.microsoft.com/ifdef-windows/announcing-a-new-visual-manifest-editor-in-the-winapp-vs-code-extension/) — v0.2 adds a form-based manifest editor with live validation and icon generation that keeps XML formatting, plus workspace-aware commands for multi-app repos.
- [VS Code Learn](https://code.visualstudio.com/learn) — Hands-on courses including Agent Foundations, Agent Customizations, Agent Extensions and Build your own Agent.
- [POSETTE 2026 talks on YouTube](https://www.postgresql.org/message-id/178334494890.108997.4210887683327017878%40wrigleys.postgresql.org) — Announcement that all 44 talks from the free virtual Postgres event (June 16-18) are online, covering Postgres core, the ecosystem, Azure Database for PostgreSQL and Azure HorizonDB.

## Packages and tools

- [OmniVec](https://github.com/AzureCosmosDB/OmniVec) — Open-source platform for embedding pipelines that keep vectors in sync with source data via change feeds. · area: ai-llm
- [WinApp VS Code extension](https://devblogs.microsoft.com/ifdef-windows/announcing-a-new-visual-manifest-editor-in-the-winapp-vs-code-extension/) — Run, debug and package Windows apps in VS Code; v0.2 adds a visual manifest editor. · area: build-tooling
- [Foundry Toolkit for VS Code](https://learn.microsoft.com/en-in/training/modules/develop-ai-agents-vs-code) — VS Code extension for building, testing and deploying agents on Microsoft Foundry. · area: ai-llm
- [.NET 11](https://devblogs.microsoft.com/dotnet/dotnet-11-preview-7/) — Preview 7 defaults to a NativeAOT CLI and the MSBuild server. · area: runtime

## Worth learning next

- Build a CDC-driven re-embedding pipeline for a RAG index (Postgres logical replication or Mongo change streams into Kafka, idempotent embedding workers).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a018082480a586a)
