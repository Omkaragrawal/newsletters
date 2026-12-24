---
title: "Google I/O 2026 Recap: Giving Agents the Keys to Everything"
source: "Last Week in Plain English"
date: 2026-05-26
topic: security
tags: [supply-chain-security, webmcp, secret-scanning, ai-agents, gemini]
link: "https://ipenewsletter.substack.com/p/google-io-2026-recap-giving-agents"
gmail_thread: "19e63a287a638574"
---

## Summary

Sunil's weekly roundup sets Google I/O 2026's push to hand agents real autonomy against a week of basic security failures. The I/O section covers Gemini 3.5 Flash, Antigravity 2.0 with an SDK and CLI, Managed Agents in the Gemini API and, most importantly in the author's view, WebMCP entering origin trial in Chrome. The security section covers GitHub losing about 3,800 internal repos to a trojanised Nx Console VS Code extension (fallout from the TanStack npm worm) and a CISA contractor's public "Private-CISA" repo full of live AWS GovCloud keys. Tidbits include Chrome's declarative partial updates, fuzzy entity matching, data-centre power use, and an open-source drift detector for AI-edited repos.

## Key takeaways

- A malicious Nx Console extension was on the VS Code Marketplace for only 18 minutes yet led to about 3,800 GitHub internal repos being stolen; the payload hunted for 1Password vaults, Claude Code configs, npm, GitHub and AWS tokens. Audit installed IDE extensions on engineering machines and lock down GitHub Actions runners.
- The TanStack worm compromised 314 npm packages; Endor Labs suggests checking for oversized `router_init.js` files (`find . -name 'router_init.js' -size +1M`) and grepping lockfiles for the published malicious hash, then wiping any hit machine.
- A contractor's public repo held 844 MB of CISA secrets (GovCloud admin keys, a browser password export, SSH keys, SAML certs, Kubernetes and ArgoCD configs) for months; push-time secret scanning with blocking enforcement on every repo, contractor accounts included, is the basic fix. No forks in GitHub event data does not prove no one cloned it.
- WebMCP lets a site expose typed tools to in-browser agents, either by annotating an HTML form (`mcp-tool="..."`) or with `navigator.modelContext.registerTool(...)`, so agents call declared actions instead of scraping rendered HTML; agents can only use registered tools, under existing Permissions Policy.
- Gemini 3.5 Flash scores 76.2% on Terminal-Bench 2.1 (above Gemini 3.1 Pro's 70.3%) and is about 4x faster and 25% cheaper than the Pro tier; Managed Agents provisions a sandboxed remote Linux agent per API call, configured with AGENTS.md and SKILL.md files.
- Chrome 148's declarative partial updates add out-of-order streaming into `<template for>` placeholders and safer HTML insertion methods to replace `innerHTML`/`insertAdjacentHTML` patterns.

## Links

### Headlines

- [WebMCP (Chrome for Developers docs)](https://developer.chrome.com/docs/ai/webmcp) — Chrome's documentation for the proposed standard that lets pages register structured tools for browser agents. (not read: fetch limit)
- [GitHub confirms breach of 3,800 repos via malicious VS Code extension (BleepingComputer)](https://www.bleepingcomputer.com/news/security/github-confirms-breach-of-3-800-repos-via-malicious-vscode-extension/) — News report on how one poisoned Nx Console install led to the theft of GitHub's internal repositories. (not read: fetch limit)
- [GitHub links repo breach to TanStack npm supply-chain attack (BleepingComputer)](https://www.bleepingcomputer.com/news/security/github-links-repo-breach-to-tanstack-npm-supply-chain-attack/) — Follow-up tying the breach to the earlier TanStack CI/CD compromise. (not read: fetch limit)
- [TanStack npm supply-chain compromise postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — TanStack's own account of how attackers chained GitHub Actions weaknesses to publish malicious packages. (not read: fetch limit)
- [CISA admin leaked AWS GovCloud keys on GitHub (Krebs on Security)](https://krebsonsecurity.com/2026/05/cisa-admin-leaked-aws-govcloud-keys-on-github/) — The report on the public "Private-CISA" repository and what it exposed. (not read: fetch limit)
- [How we got a CISA GitHub leak taken down in 26 hours (GitGuardian)](https://blog.gitguardian.com/how-we-got-a-cisa-github-leak-taken-down-in-26-hours/) — The finder's write-up of detecting the leak and the escalation path to get it removed. (not read: fetch limit)

### Tidbits

- [Chrome previews declarative partial updates](https://developer.chrome.com/blog/declarative-partial-updates) — Chrome's post on out-of-order HTML streaming with `<template for>` and new HTML insertion APIs. (not read: fetch limit)
- Other tidbits (a fuzzy-matching pipeline that took a Crunchbase join from 58% to 100%, Google Search's AI redesign, a breakdown of where five-tool scraping stacks fail, data centres at 6% of US electricity with 13% of cloud use from "zombie" workloads, California exempting open-source OSes from age verification) were only reachable through tracking links. (not read: failed)

## Packages and tools

- [Nx Console](https://nx.dev/) — Nx monorepo tooling's VS Code extension, whose trojanised version caused the GitHub breach. · area: build-tooling
- [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) — Popular React router (about 12.7M weekly downloads) hit by the worm; verify installed versions against known-safe hashes. · area: frontend-ui
- [Google Antigravity](https://antigravity.google/) — Google's agent-first dev platform; 2.0 adds an SDK and CLI with subagents, hooks, terminal sandboxing and credential masking. · area: ai-llm
- [GitGuardian](https://www.gitguardian.com/) — Secret-detection service whose public-GitHub scanner found the CISA leak. · area: security

## Worth learning next

- Enable GitHub push protection for secrets on all your repos and add a pre-commit secret scanner (for example gitleaks) to Node.js projects.
- Prototype a WebMCP tool on a simple form to see how agent-callable actions differ from building a backend MCP server.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/google-io-2026-recap-giving-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e63a287a638574)
