---
title: "OpenCode, Amazon's vibe-coding woes, and Nvidia's Nemoclaw"
source: "The New Stack"
date: 2026-03-13
topic: llm-usage
tags: [digest, coding-agents, ai-code-review, agent-skills, mcp, vibe-coding]
link: ""
gmail_thread: "19ce7487de27a8d0"
---

## Summary

Issue 511 of The New Stack's weekly mail, a week-in-review dominated by coding agents: OpenCode's new subscription and why open-source agents like it fix vendor lock-in, the Markdown-skills-versus-MCP debate for configuring agents, Anthropic's multi-agent code review for Claude Code, Codex on Windows, and the new AerynOS Linux distro. It also points to reports of AI-assisted changes causing outages at Amazon, Nvidia's NemoClaw (OpenClaw with guardrails), and an interview with the VS Code product lead on moving to weekly releases thanks to AI. Reader favourites cover JetBrains' Junie CLI and Air, running a local AI server on Debian/Ubuntu, MariaDB buying GridGain, and Cursor Automations. A podcast with Inception's CEO on its diffusion LLM Mercury 2 rounds it out. Webinar promos and the TDS writer programme are left out.

## Key takeaways

- Faster AI-assisted shipping needs stronger review, not less: Amazon's reported outages from AI-assisted changes led to senior sign-off on such changes, while Anthropic answers with parallel review agents.
- VS Code went from monthly to weekly releases after 10 years, and its product lead credits AI for making the faster cadence workable; they build VS Code with VS Code and its AI features.
- Agent configuration is splitting into two layers: Markdown skills/instructions for how to work, and MCP servers for live tool access; each has a context and maintenance cost.
- Open-source agents (OpenCode, Cline, Aider) let you swap model providers, which is their main appeal over vendor-tied tools.
- Diffusion LLMs generate many tokens in parallel; Inception claims Mercury 2 is about 10x faster than leading autoregressive chat models.

## Links

### Week in review

- [How VS Code builds with AI (interview with Pierce Boggan)](https://thenewstack.io/vs-code-ai-copilot/) — The VS Code and GitHub Copilot product lead on the team moving to weekly releases and dogfooding its AI features. (not read: fetch limit)
- [Inception Labs says its diffusion LLM is 10x faster than Claude, ChatGPT, Gemini](https://pocketcasts.com/podcast/the-new-stack-podcast/18910720-189c-0132-b004-5f4c86fd3263/inception-labs-says-its-diffusion-llm-is-10x-faster-than-claude-chatgpt-gemini/ae71f330-fbc3-451a-9f21-dcc154883633) — The New Stack Agents episode with Stefano Ermon on how Mercury 2 uses diffusion for speed. (not read: fetch limit)
- [Open source coding agents like OpenCode, Cline and Aider are solving a huge headache for developers](https://thenewstack.io/open-source-coding-agents-like-opencode-cline-and-aider-are-solving-a-huge-headache-for-developers/) — Why model-agnostic open-source agents appeal to developers tired of lock-in; the issue also mentions OpenCode's new subscription plan. (not read: fetch limit)
- [Skills vs MCP: agent architecture](https://thenewstack.io/skills-vs-mcp-agent-architecture/) — The Markdown-vs-MCP debate over how to give agents instructions and tools. (not read: fetch limit)
- [Anthropic's multi-agent code review for Claude Code](https://thenewstack.io/?p=22816662) — Coverage of Claude Code's code review feature that dispatches several agents to check a pull request. (not read: fetch limit)
- [OpenAI's Codex is now on Windows](https://thenewstack.io/openais-codex-is-now-on-windows/) — The Codex app arriving on Windows. (not read: fetch limit)
- [AerynOS, a new Linux distribution](https://thenewstack.io/aerynos-linux-distribution/) — A look at a distro built from scratch around performance and safe atomic updates. (not read: fetch limit)
- [Amazon and AI-assisted errors](https://thenewstack.io/amazon-ai-assisted-errors/) — Reporting on outages linked to AI-assisted code changes at Amazon. (not read: fetch limit)
- [NemoClaw: OpenClaw with guardrails](https://thenewstack.io/nemoclaw-openclaw-with-guardrails/) — Nvidia's reported plan for a guarded version of the OpenClaw agent. (not read: fetch limit)

### Reader favourites

- [JetBrains names the debt AI agents leave behind](https://thenewstack.io/jetbrains-names-the-debt-ai-agents-leave-behind/) — JetBrains launches Junie CLI and Air as context-aware, vendor-neutral tooling for agentic coding. (not read: fetch limit)
- [How to deploy an AI server on your Debian/Ubuntu server](https://thenewstack.io/how-to-deploy-an-ai-server-on-your-debianubuntu-server/) — A how-to for running models locally so data stays private. (not read: fetch limit)
- [With GridGain acquisition, MariaDB bets on in-memory computing and Apache Ignite](https://thenewstack.io/?p=22816612) — MariaDB plans to pair its relational database with GridGain's in-memory platform to cut latency for agentic apps. (not read: fetch limit)
- [Cursor builds always-on agents to tackle developer task tedium](https://thenewstack.io/?p=22816636) — Cursor Automations: background agents for code review, bug fixes and triage. (not read: fetch limit)

## Packages and tools

- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent that works with many model providers; new paid plan. · area: ai-llm
- [Cline](https://github.com/cline/cline) — Open-source coding agent for VS Code. · area: ai-llm
- [Aider](https://github.com/Aider-AI/aider) — Open-source terminal pair-programming agent. · area: ai-llm
- [Codex](https://developers.openai.com/codex/app/windows) — OpenAI's coding agent app, now on Windows. · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's coding agent, now with multi-agent code review. · area: ai-llm
- [Junie](https://www.jetbrains.com/junie/) — JetBrains' coding agent, now with a CLI. · area: ai-llm
- [JetBrains Air](https://www.jetbrains.com/air/) — JetBrains' agentic development environment. · area: ai-llm
- [Cursor](https://cursor.com/blog/automations) — AI editor; Automations run always-on background agents. · area: ai-llm
- [NemoClaw](https://nvidia.com/nemoclaw) — Nvidia's guarded OpenClaw distribution. · area: ai-llm
- [AerynOS](https://github.com/AerynOS) — New independent Linux distribution with atomic updates. · area: devops-infra
- [Apache Ignite](https://ignite.apache.org/) — Distributed in-memory computing platform behind GridGain. · area: databases-orms
- [MariaDB](https://mariadb.org/) — Relational database acquiring GridGain. · area: databases-orms
- [Mercury 2](https://www.inceptionlabs.ai/) — Inception's diffusion-based LLM. · area: ai-llm

## Worth learning next

- Set up an AI review step in CI for a Node.js repo and measure what it catches versus human review.
- Decide per tool whether an agent should get a Markdown skill or an MCP server, based on how often it needs live data.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce7487de27a8d0)
