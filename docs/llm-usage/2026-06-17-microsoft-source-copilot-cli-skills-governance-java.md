---
title: "GitHub Copilot CLI skills, Governing Toolkit and Java modernisation"
source: "Microsoft.Source"
date: 2026-06-17
topic: llm-usage
tags: [github-copilot, agent-skills, agent-governance, mcp, dotnet, java]
link: ""
gmail_thread: "19ed388d2ee6379a"
---

## Summary

Microsoft's monthly developer newsletter rounds up agent tooling around GitHub Copilot: Awesome GitHub Copilot as a searchable site of plugins, agents and workflows, Build-CLI (a Copilot CLI skill that maps your project's dependencies to relevant Microsoft Build sessions), Agent Skills in Visual Studio, Work IQ plugins that connect Copilot to Microsoft 365 data through MCP, pairing the Agent Governance Toolkit with Microsoft Agent Framework, and CLI-driven Java modernisation. It also notes SkiaSharp 4.0 and lists upcoming events (not covered here).

## Key takeaways

- Skills are becoming the common unit across tools: Copilot CLI and Visual Studio both load reusable instruction sets that handle builds, scaffolding and team standards on demand.
- Governance can live inside the agent runtime: the Agent Governance Toolkit applies policy, security and cost controls to Agent Framework workflows in Python and .NET.
- Java modernisation with AI is framed as a pipeline: assess, upgrade, containerise, then migrate databases, scripted through the CLI so it scales across a portfolio.
- Build-CLI shows a neat pattern for learning: let an agent read your dependency graph and surface only the talks and samples relevant to your stack.

## Links

- [Awesome GitHub Copilot just got a website, a learning hub and plugins](https://developer.microsoft.com/blog/awesome-github-copilot-just-got-a-website-and-a-learning-hub-and-plugins/) — Microsoft's post introducing the searchable [awesome-copilot site](https://awesome-copilot.github.com/). (not read: fetch limit)
- [Microsoft Agent Framework and Agent Governance Toolkit, better together](https://devblogs.microsoft.com/agent-framework/governance-at-the-speed-of-agents-microsoft-agent-framework-and-agent-governance-toolkit-better-together/) — How to wire the toolkit's policy and cost controls into Agent Framework agents. (not read: fetch limit)
- [Introducing the Agent Governance Toolkit](https://opensource.microsoft.com/blog/2026/04/02/introducing-the-agent-governance-toolkit/) — Microsoft's open-source launch post for the toolkit. (not read: fetch limit)
- The Build-CLI skill, Build GitHub repos, Agent Skills in Visual Studio, Work IQ plugins and Java modernisation pages were only reachable through tracking links. (not read: failed)

## Packages and tools

- [Build-CLI](https://awesome.ecosyste.ms/projects/github.com%2Fmicrosoft%2Fbuild-cli) — GitHub Copilot CLI skill that links a project's dependencies to Microsoft Build sessions. · area: ai-llm
- [Agent Governance Toolkit](https://microsoft.github.io/agent-governance-toolkit/) — Open-source policy, security and cost controls for agents in Python and .NET. · area: security
- [SkiaSharp](https://github.com/mono/SkiaSharp) — 4.0 brings Skia engine updates for rendering quality, codecs and performance across .NET. · area: frontend-ui
- [GitHub Copilot CLI](https://github.com/github/copilot-cli) — Terminal agent that loads skills such as Build-CLI. · area: ai-llm

## Worth learning next

- Compare a Copilot CLI skill with a Claude Code skill for the same team convention to see how portable skills are.
- Skim the Agent Governance Toolkit's policy model for ideas on per-agent cost budgets.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed388d2ee6379a)
