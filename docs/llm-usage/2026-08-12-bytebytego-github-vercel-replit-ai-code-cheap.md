---
title: "GitHub vs Vercel vs Replit: What Dev Platforms Do When AI Code Is Cheap"
source: "ByteByteGo"
date: 2026-08-12
topic: llm-usage
tags: [coding-agents, sandboxing, mcp, verification, developer-platforms]
link: "https://blog.bytebytego.com/p/github-vs-vercel-vs-replit-what-dev"
gmail_thread: "19ff69eff6e2a6a1"
---

## Summary

Once models can write working code cheaply, generation stops being what developer platforms can charge for, so the hard problems move to where agent code runs, how it is verified and how it reaches production. The post traces one unit of work through three platforms: GitHub bets on orchestrating many vendors' agents inside the pull request flow, Vercel on taking generated code safely to production in Firecracker microVM sandboxes, and Replit on a self-testing loop that drives a real browser. It closes with MCP as the shared plumbing and the trade-offs of each bet.

## Key takeaways

- When code generation is cheap, value moves to three questions: where does the agent run the code (and how is that kept safe), how is it verified to work, and how does it reach production and who may ship it.
- GitHub treats the model as swappable: its coding agent runs each task in a fresh, single-use Actions-backed Linux environment and opens a draft PR for human review, while Agent HQ routes work across agents from several vendors and AGENTS.md files plus a control plane carry rules, audit logs and model-access policy.
- Vercel runs untrusted generated code in Firecracker microVMs and bills agent workloads by active CPU time (Fluid compute), so time spent waiting on a model response is not charged; v0 now works on a real repo with branch-per-chat and PR-based deploys.
- Replit's Agent 3 loops generate, run, test, fix until tests pass, with a testing subagent driving a real browser to catch "Potemkin interfaces" (UI that looks done but fails when used); this lets it run 200+ minutes unattended at a median of about 20 cents of testing per session.
- MCP replaces N x M custom integrations with one protocol (hosts create clients that connect to servers exposing tools, resources and prompts), but a shared entry point concentrates risk, so controlling which servers an agent can reach and at what permission level becomes a core problem.

## Links

### References

- [Overview of Copilot cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent) — GitHub docs on the agent that works in its own ephemeral Actions-powered environment and opens PRs. (not read: fetch limit)
- [GitHub Copilot coding agent 101: Getting started with agentic workflows on GitHub](https://github.blog/ai-and-ml/github-copilot/github-copilot-coding-agent-101-getting-started-with-agentic-workflows-on-github/) — Introductory guide to assigning issues to the coding agent and reviewing its draft PRs. (not read: fetch limit)
- [Introducing Agent HQ: Any agent, any way you work](https://github.blog/news-insights/company-news/welcome-home-agents/) — Announces mission control for assigning and steering agents from several vendors inside GitHub and VS Code. (not read: fetch limit)
- [GitHub Copilot app: The agent-native desktop experience](https://github.blog/news-insights/product-news/github-copilot-app-the-agent-native-desktop-experience/) — GitHub's desktop app built around managing agent work. (not read: fetch limit)
- [Introducing the new v0](https://vercel.com/blog/introducing-the-new-v0) — Rebuilt v0 that imports a real repo into a sandbox, with branch-per-chat, PRs and deploy on merge. (not read: fetch limit)
- [The AI Cloud: A unified platform for AI workloads](https://vercel.com/blog/the-ai-cloud-a-unified-platform-for-ai-workloads) — Vercel's pitch for running AI workloads, including Fluid compute billed on active CPU time. (not read: fetch limit)
- [Vercel Sandbox](https://vercel.com/docs/vercel-sandbox) — Docs for Firecracker microVM sandboxes that run untrusted code. (not read: fetch limit)
- [Introducing Agent 3: Our Most Autonomous Agent Yet](https://replit.com/blog/introducing-agent-3-our-most-autonomous-agent-yet) — Replit's agent with a reflection loop and much longer autonomous runs. (not read: fetch limit)
- [Enabling Agent 3 to Self-Test at Scale with REPL-Based Verification](https://replit.com/blog/automated-self-testing) — How a browser-driving testing subagent catches features that only look finished, at low cost per session. (not read: fetch limit)
- [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) — Anthropic's announcement of MCP as one standard for connecting AI apps to tools and data. (not read: fetch limit)
- [MCP architecture](https://modelcontextprotocol.io/specification/latest/architecture) — Spec page on hosts, clients and servers and the tools, resources and prompts servers expose. (not read: fetch limit)
- [Agents and AI on Stripe](https://docs.stripe.com/ai) — Stripe's docs for agent use, including its official MCP server. (not read: fetch limit)
- [Create claimable sandboxes](https://docs.stripe.com/sandboxes/claimable-sandboxes) — Stripe docs on sandboxes an app-building platform creates for its users, who can later claim them, so an agent can set up payments without real credentials. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot coding agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent) — Cloud agent that works in an ephemeral environment and opens draft PRs. · area: ai-llm
- [v0](https://vercel.com/blog/introducing-the-new-v0) — Vercel's app generator, now repo-backed with Git workflow. · area: ai-llm
- [Vercel Sandbox](https://vercel.com/docs/vercel-sandbox) — Firecracker microVM sandboxes for untrusted code. · area: devops-infra
- [Replit Agent](https://replit.com/) — Agent with a self-testing reflection loop and browser-driven verification. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol connecting agents to tools, resources and prompts. · area: ai-llm
- [Stripe MCP server](https://docs.stripe.com/mcp) — Official MCP server for Stripe payment operations. · area: ai-llm

## Worth learning next

- Isolation options for running agent-generated code (containers vs gVisor vs Firecracker microVMs) and their cost per unit of compute.
- End-to-end verification for agent output: browser-driven tests (Playwright) as a gate before PRs.
- MCP server permission scoping and allow-lists in a team setting.

## Source

- Issue on the web: https://blog.bytebytego.com/p/github-vs-vercel-vs-replit-what-dev
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff69eff6e2a6a1)
