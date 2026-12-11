---
title: "The Roundup by ByteByteGo"
source: "ByteByteGo"
date: 2026-11-11
topic: llm-usage
tags: [coding-agents, code-review, ai-spend, supply-chain-security, php]
link: "https://blog.bytebytego.com/p/the-roundup-by-bytebytego"
---

## Summary

A roundup of software-development trends: agents now open a large share of pull requests, Anthropic replaced Git in its monorepo, GitHub made model routing and usage-based Copilot billing the default, Anthropic's S-1 gave the first audited numbers on AI coding economics, and two critical PHP engine RCE bugs ("PHP2Shell") were exploited before patches landed. The common thread is that writing code is getting cheap, while review, CI and security verification are the new bottlenecks.

## Key takeaways

- GitHub Octoverse: over 40% of September PRs started as an agent-written first draft (up from 17% in March); 90% of agent-involved PRs merged within two weeks, which may signal weak review rather than good code.
- Anthropic moved its monorepo to an in-house VCS (Scion) with a team of 7; daily merges went from ~2,500 to 30,000+ and it uses far less CPU/memory than the Git mirror fleet. Throughput without a revert/defect rate is an incomplete metric.
- The bottleneck is shifting from generating code to verifying it: human review time, CI capacity and merge rate. Expect tooling to focus on verification.
- GitHub Copilot Fusion routes each step to a model automatically, and Enterprise moved to pay-per-use credits. That raises governance questions (which model saw which code) and makes AI spend spiky with long-running agents.
- Start measuring AI outcomes (cycle time, escaped defects, review load) now; AI spend will be scrutinised like cloud spend was in 2022. Lock down agent internet access.
- Treat the language runtime as a dependency: PHP2Shell (CVSS 9.2, unauthenticated RCE) hit mostly end-of-life PHP versions, and exploitation started before the KEV listing. Inventory runtime versions (Node.js included) alongside packages.

## Worth learning next

- Tracking Node.js runtime EOL and CVEs in CI, not just npm dependencies.
- Setting up review guardrails and metrics for agent-authored PRs on a backend team.
