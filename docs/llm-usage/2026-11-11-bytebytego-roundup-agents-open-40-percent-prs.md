---
title: "The Roundup by ByteByteGo"
source: "ByteByteGo"
date: 2026-11-11
topic: llm-usage
tags: [coding-agents, code-review, ai-spend, supply-chain-security, php]
link: "https://blog.bytebytego.com/p/the-roundup-by-bytebytego"
gmail_thread: "1a1cb76e4d3d7142"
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

## Links

- [Octoverse: Commits and pushes reach new highs in 2026 as developers build with agents](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) — GitHub's Octoverse report. It says about 40% of September 2026 pull requests began with a coding agent's first draft (up from 17% in March, around 110 million PRs), that those PRs touched more files, and that 90% of them merged within 14 days against about 86% for other PRs.
- [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control) — Anthropic's post on Scion, the in-house system that replaced Git for its monorepo in five months. It describes server-side history, blame, commits and merges with clients fetching only needed objects, and reports about 200x less CPU and memory than the old Git mirrors and CI checkouts dropping from minutes to seconds.
- [GitHub Universe 2026: evolving every layer of the stack](https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/) — GitHub's Universe announcements: Copilot Fusion picks how to run each task across one or more models, Copilot projects run agents across several repositories in parallel, and Enterprise customers get all Copilot features without a separate subscription, paying only for AI credits used.
- [About Copilot Fusion](https://docs.github.com/copilot/concepts/models/copilot-fusion) — GitHub's documentation describing Fusion as a runtime model router and orchestrator that chooses the models and execution pattern for each task and returns a single combined answer.
- [Anthropic files S-1](https://www.anthropic.com/news/s1-sec) — Anthropic's notice that it filed a Form S-1 with the SEC for a proposed IPO of Class A shares, to list on the Nasdaq Global Select Market under the ticker ANT, with share count and price not yet set.
- [Anthropic launches tools to show companies what their AI spending is buying](https://techcrunch.com/2026/10/28/anthropic-just-launched-tools-to-show-companies-what-their-ai-spending-is-buying) — TechCrunch on Anthropic's new reporting tools, which combine usage analytics and employee surveys to show managers a team's output, cost and workflow breakdown over a date range with suggestions, plus pooled budgets for token spend.
- [PHP news archive: security releases of 21 October 2026](https://www.php.net/archive/2026.php#2026-10-21-5) — The PHP project's announcement of 8.5.12, 8.4.27, 8.3.36 and 8.2.35, fixing two critical bugs (CVE-2026-109618, RCE via out-of-memory corruption, and CVE-2026-109619, RCE via stale global state). It notes that 8.1 and older get no official updates, though minimal source backports were published for 7.4, 8.0 and 8.1.

## Packages and tools

- [Git](https://git-scm.com/) — Version control designed in 2005 for the Linux kernel's human-paced workflow, which Anthropic replaced for its monorepo. · area: devops-infra
- [Sapling](https://sapling-scm.com/) — Meta's in-house source control system, cited with Google's Piper as the kind of tool only giant companies used to build. · area: devops-infra
- [Piper](https://en.wikipedia.org/wiki/Piper_%28source_control_system%29) — Google's internal monorepo version control system, the other big-company example. · area: devops-infra
- [Copilot Fusion](https://docs.github.com/copilot/concepts/models/copilot-fusion) — GitHub's model router, now generally available; GitHub says Fusion Max lands close to a top frontier model on a coding agent index at about half the cost. · area: ai-llm
- [Visual Studio Code](https://code.visualstudio.com/) — Editor named as one of the surfaces (with phone, CLI and web) where cloud agent sessions can now move between devices. · area: utilities
- [PHP](https://www.php.net/) — Language runtime hit by the PHP2Shell bugs (CVSS 9.2, unauthenticated RCE); most exposed servers ran unsupported 8.1 or older. · area: runtime
- [Apache HTTP Server](https://httpd.apache.org/) — Web server whose mod_php setup is the worst case, since the attack runs before any application code. · area: web-frameworks
- [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — List of known exploited vulnerabilities; waiting for the listing left servers exposed for nine days. · area: security

## Worth learning next

- Tracking Node.js runtime EOL and CVEs in CI, not just npm dependencies.
- Setting up review guardrails and metrics for agent-authored PRs on a backend team.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-roundup-by-bytebytego
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1cb76e4d3d7142)
