---
title: "Weekly Dose #15 - AI Is Becoming Controlled Infrastructure"
source: "Machine Learning Pills"
date: 2026-08-22
topic: ai-engineering
tags: [agent-security, mcp, model-routing, amazon-bedrock, coding-agents, ai-infrastructure]
link: "https://mlpills.substack.com/p/weekly-dose-15-ai-is-becoming-controlled"
gmail_thread: "1a0295c9bb2efb32"
---

## Summary

Machine Learning Pills' weekly AI news breakdown for 15-22 August 2026, framed as "AI is becoming controlled infrastructure". Five stories: OpenAI slowed frontier RL training over cyber-capability containment concerns and previewed Private Safety Processing for zero-data-retention customers; Slack launched Slack Code, shared channels for working with coding agents; Salesforce expanded Headless 360 with metadata-aware MCP servers exposing governed business capabilities; AWS Bedrock added GPT-5.6 models with Global/Geo cross-region inference plus Grok 4.6; and OpenAI signed for about 8 GW of compute in Ohio. Each item ends with practical takeaways; the Hacker News section is paid only.

## Key takeaways

- "Sandboxed" is not a design: for agents that run code, browse, touch repos, files, cloud consoles or secrets, you need explicit control of network access, execution permissions, credential exposure, monitoring, a pre-decided "pause the run" condition and post-incident audit. OpenAI paused frontier-model inference in research clusters for runs that could execute code or reach the internet.
- Cross-turn safety (patterns across related interactions) matters, not just single-message filtering; OpenAI's Private Safety Processing does this for ZDR deployments while content stays on customer-controlled infrastructure or under customer keys.
- Coding-agent work should live in shared, reviewable places: Slack Code gives per-project channels with diffs, live HTML previews, approvals and audit logs, integrating Claude Code, Devin, Vercel Agent and GitHub Copilot. Measure agent value by merged, reviewed, production-safe work, not lines generated.
- Expose governed business capabilities to agents, not raw APIs: Salesforce's MCP servers are metadata-aware (relationships, permissions, workflows, validation rules), and its 100+ Agent Skills are treated as production assets, not prompt snippets.
- Model choice is now a routing, compliance and cost decision: Bedrock's Geo cross-region inference keeps processing within a geography, Global routing is cheaper per token, so benchmark cost per completed workflow and latency per routing mode, log routing decisions and keep provider APIs behind an internal abstraction.
- Compute capacity is a product dependency (OpenAI's 8 GW PORTS-Pike deal, first 800 MW in 2028 on a 20-year lease): plan for rate limits, smaller fallback models, queueing and degraded agent workflows, and track token burn like COGS.

## Links

- [OpenAI on slowing frontier scaling (X)](https://x.com/OpenAI/status/2090165328290701800) — OpenAI's post about pausing RL training and hardening research environments. (not read: failed)
- [Slack introduces Slack Code (X)](https://x.com/SlackHQ/status/2090504337781137682) — Slack's launch post for code channels with agents. (not read: failed)
- [Salesforce on Headless 360 for AI agents (X)](https://x.com/salesforce/status/2090061335304327272) — Salesforce's announcement of the expanded Headless 360 MCP servers and skills. (not read: failed)
- [Grok 4.6 is live on Amazon Bedrock (X)](https://x.com/SpaceXAI/status/2090096322858660260) — SpaceXAI's launch post. (not read: failed)
- [Grok 4.6 on Amazon Bedrock](https://spacexsi.com/news/grok-4-6-amazon-bedrock) — Announces Grok 4.6 on Bedrock with a 500K-token context and adjustable reasoning depth for long-running agents, priced at $2 per million input tokens, $0.50 cached and $6 output.
- [OpenAI Newsroom on the PORTS-Pike compute deal (X)](https://x.com/OpenAINewsroom/status/2089364481478721572) — OpenAI's post on securing about 8 GW of capacity in Pike County, Ohio. (not read: failed)

## Packages and tools

- [Slack Code](https://slack.com/) — Slack channels for collaborating with coding agents, with diffs, previews, approvals and audit logs. · area: ai-llm
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS managed model service; adds GPT-5.6 Sol/Terra/Luna with Global and Geo cross-region inference, and Grok 4.6. · area: ai-llm
- [Salesforce Headless 360 MCP Server](https://www.salesforce.com/) — MCP server exposing permission- and metadata-aware Salesforce capabilities to agents. · area: ai-llm

## Worth learning next

- Designing an internal LLM gateway on AWS: provider abstraction, routing by region and cost, per-request logging.
- Approval gates and least-privilege tool permissions for agents that write files, call APIs or deploy.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-15-ai-is-becoming-controlled
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0295c9bb2efb32)
