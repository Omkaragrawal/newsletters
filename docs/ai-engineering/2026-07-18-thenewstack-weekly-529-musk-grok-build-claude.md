---
title: "Musk doesn't need Grok to beat Claude"
source: "The New Stack"
date: 2026-07-18
topic: ai-engineering
tags: [coding-agents, open-source, ai-compute, mcp, kubernetes, observability]
link: ""
gmail_thread: "19f755280a051d65"
---

## Summary

The New Stack's weekly update (issue 529). The lead story: SpaceXAI open-sourced its terminal coding agent Grok Build under Apache 2.0, a direct play against Claude Code and Codex, while reportedly earning $1.25 billion a month renting compute to Anthropic. The essential reads cover DoorDash's CLI for agents, GoDaddy's agent-ready registrar API and the guardrails it needed, Linus Torvalds telling AI critics to fork Linux, Krumware's Epinio MCP server for Kubernetes, and agentic AI for root cause analysis.

## Key takeaways

- Giving away the coding-agent harness pressures rivals on price; SpaceXAI can afford it because its compute deals (about $2.3 billion a month across Anthropic, Google and Reflection) make it a winner whichever agent developers choose.
- Coding-agent harnesses are becoming a commodity; the money is in models and compute, so pick an agent for workflow fit, not lock-in.
- Consumer and infrastructure companies (DoorDash, GoDaddy) are shipping CLIs and APIs aimed at AI agents, and opening domain purchase and DNS to agents quickly forced spending and safety guardrails.
- An MCP server over a Kubernetes PaaS (Epinio) lets developers and agents deploy to the cluster without learning its internals, framing platform engineering as the path to AI readiness.
- Running everything in public cloud is often why bills keep rising; some steady workloads belong back on-prem (TNS episode with Summit).

## Links

- [Musk open-sourced Grok Build to fight Anthropic. Anthropic pays him $1.25 billion a month.](https://thenewstack.io/musk-spacexai-grok-open-source/) — Grok Build, SpaceXAI's terminal coding agent, is now Apache 2.0; with Bloomberg reporting large compute payments from Anthropic and others, the piece argues SpaceXAI profits from a bigger coding-agent market even when developers pick Claude.
- ["They're dead if they don't offer this": DoorDash's CLI for agents may be out of necessity](https://thenewstack.io/doordash-cli-agents-order/) — DoorDash launched a terminal tool that lets AI agents order food; the article asks whether it is good business or a defensive necessity. (not read: fetch limit)
- [GoDaddy opened its registrar to AI agents. Then it had to build guardrails.](https://thenewstack.io/godaddy-developer-platform-domains/) — GoDaddy's developer platform adds APIs and a CLI for domain search, purchase and DNS, with safeguards for agent use. (not read: fetch limit)
- [Linus Torvalds tells AI haters to walk away from Linux, or go fork it](https://thenewstack.io/torvalds-linux-ai-stance/) — Torvalds says the kernel welcomes AI tools, a shift from his 2024 scepticism. (not read: fetch limit)
- [Krumware just gave Kubernetes an MCP server](https://thenewstack.io/krumware-epinio-kubernetes-mcp/) — Epinio plus a new MCP server to close the gap between local development and the cluster. (not read: fetch limit)
- [Agentic AI in observability: accelerating root cause analysis](https://thenewstack.io/agentic-ai-observability-operations/) — How SRE and DevOps teams use generative and agentic AI to speed up RCA, cut alert noise and share data across environments. (not read: fetch limit)

## Packages and tools

- [Grok Build](https://thenewstack.io/musk-spacexai-grok-open-source/) — SpaceXAI's terminal coding agent, now open source under Apache 2.0. · area: ai-llm
- [Epinio](https://github.com/epinio/epinio) — Application platform on Kubernetes that pushes code to the cluster; now has an MCP server. · area: devops-infra

## Worth learning next

- Compare open-source coding-agent harnesses (Grok Build and others) against Claude Code on one Node.js repo.
- Designing APIs and CLIs that AI agents call safely: spending limits, confirmation steps and idempotency.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f755280a051d65)
