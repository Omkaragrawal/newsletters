---
title: "NET 11 preview 2, GitHub Agentic Workflows and SQL 2025 updates"
source: "Microsoft.Source"
date: 2026-03-18
topic: backend-apis
tags: [dotnet, github-actions, coding-agents, vector-search, github-copilot, digest]
link: ""
gmail_thread: "19cfee7eb5ad2ff9"
---

## Summary

Microsoft's monthly developer digest. The useful items are the .NET 11 Preview 2 release, GitHub Agentic Workflows (Markdown-defined tasks that run coding agents inside GitHub Actions), WinGet Configuration for one-command dev machine setup, an Azure Friday episode on vector search in SQL Server 2025, the .NET AI Essentials overview and a Copilot prompt cookbook. The rest of the mail is event listings (Build 2026, JDConf, Copilot Dev Days, Cosmos DB Conf), which are left out here. All links in the mail are tracking redirects, so the pages below were found by title and could not be opened in this run.

## Key takeaways

- GitHub Agentic Workflows let you describe a repository chore (issue triage, docs updates, test or code-quality fixes) in a Markdown file that a coding agent executes in GitHub Actions; treat them like any CI job with scoped permissions and review of what they change.
- SQL Server 2025 brings vector search into the relational engine: store embeddings, build a DiskANN index and combine vector similarity with ordinary SQL filters in one query, which can remove the need for a separate vector store for many RAG apps.
- WinGet Configuration files declare a whole Windows dev environment (tools, settings) so a fresh machine is ready in one command, the Windows answer to dotfiles plus a package manifest.
- .NET's AI building blocks (Microsoft.Extensions.AI and vector data abstractions) give one interface over model providers, vector stores, agents and MCP, similar to what Vercel's AI SDK does for Node.js.

## Links

### What's new

- [.NET 11 Preview 2](https://devblogs.microsoft.com/dotnet/dotnet-11-preview-2) — Second preview of .NET 11 with performance and language updates across C# 15, Blazor and .NET MAUI. (not read: fetch limit)
- [Automate repository tasks with GitHub Agentic Workflows](https://github.blog/ai-and-ml/automate-repository-tasks-with-github-agentic-workflows/) — Intent-driven workflows written in Markdown that run coding agents in GitHub Actions to handle triage, documentation, testing and code quality. (not read: fetch limit)
- [WinGet Configuration: Set Up Your Dev Machine in One Command](https://developer.microsoft.com/blog/winget-configuration-set-up-your-dev-machine-in-one-command/) — Going from a fresh Windows install to a ready-to-code machine with a single configuration file, with Copilot CLI helping to write and standardise it. (not read: fetch limit)

### Learning

- [GitHub Copilot Chat Cookbook](https://docs.github.com/en/copilot/tutorials/copilot-chat-cookbook) — Example prompts for debugging, refactoring, testing and other everyday tasks with Copilot Chat. (not read: fetch limit)
- [Announcing public preview of DiskANN in SQL Server 2025](https://techcommunity.microsoft.com/blog/SQLServer/announcing-public-preview-of-diskann-in-sql-server-2025/4414683) — Background for the Azure Friday episode, which walks through model definition, embedding generation with Azure OpenAI, DiskANN indexing and hybrid vector plus relational queries; the episode page itself was not found. (not read: fetch limit)
- [.NET AI Essentials: The Core Building Blocks Explained](https://devblogs.microsoft.com/dotnet/dotnet-ai-essentials-the-core-building-blocks-explained/) — Overview of the .NET libraries for unified model access, vector data, agent workflows and MCP. (not read: fetch limit)
- [Mastering GitHub Copilot for Paired Programming](https://github.com/microsoft/Mastering-GitHub-Copilot-for-Paired-Programming) — Microsoft's free multi-module course on driving multi-step work with Copilot, from planning and architecture to code, tests and iteration. (not read: fetch limit)

## Packages and tools

- [GitHub Agentic Workflows (gh-aw)](https://github.github.com/gh-aw/index.html) — Markdown-defined agent tasks that run in GitHub Actions; technical preview · area: devops-infra
- [WinGet Configuration](https://learn.microsoft.com/windows/package-manager/configuration) — Declarative Windows dev machine setup via `winget configure` · area: devops-infra
- [Microsoft.Extensions.AI](https://devblogs.microsoft.com/dotnet/introducing-microsoft-extensions-ai-preview/) — .NET abstraction over chat and embedding model providers · area: ai-llm
- [GitHub Copilot](https://docs.github.com/en/copilot) — AI coding assistant in editors, CLI and GitHub · area: ai-llm

## Worth learning next

- Try a GitHub Agentic Workflow for issue triage on one of your own repos and compare it with a plain Actions job.
- Compare in-database vector search (SQL Server 2025, pgvector) with a separate vector store for a Node.js RAG service.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfee7eb5ad2ff9)
