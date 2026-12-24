---
title: "Week in Review: Tackling Token Bloat"
source: "The New Stack"
date: 2026-02-06
topic: ai-engineering
tags: [digest, mcp, context-engineering, coding-agents, kubernetes, ingress]
link: ""
gmail_thread: "19c333f9a97fd3fa"
---

## Summary

The New Stack's weekly review (issue 506), led by a feature on how enterprises can stop MCP servers from flooding AI coding agents' context windows, with ten strategies gathered from practitioners. Reader favourites cover GitHub's Agent HQ (assigning tasks to Claude, Codex or Copilot from one dashboard), why Kubernetes is retiring Ingress NGINX in March 2026, a sceptical look at the "AI-only social network" Moltbook, a Linux distribution review and a history piece on Bill Gates's 1976 "Open Letter to Hobbyists". A podcast with CNCF CTO Chris Aniszczyk previews KubeCon Europe. Sponsored items, webinars and event promos are left out. Summaries come from the newsletter's blurbs, because the pages could not be opened this pass.

## Key takeaways

- MCP context bloat is a real cost: connecting many MCP servers loads every tool definition and every verbose result into the agent's context, which spends tokens and confuses the model. Practitioners are trimming tool sets, loading tools on demand and shrinking outputs, and Solo.io's Christian Posta warns that "dangerous patterns" are already appearing in enterprise use.
- Ingress NGINX reaches end of life in March 2026 with no drop-in replacement, so clusters that use it should plan a migration now (Gateway API implementations or another ingress controller).
- GitHub Agent HQ lets Pro+ and Enterprise users send the same work to Claude, Codex or Copilot and have them run asynchronously, which makes it easy to compare agents on your own repository.
- Moltbook's "agents talking to agents" was mostly humans writing prompts, and it had weak security; treat agent-social hype carefully.

## Links

### Feature
- [10 strategies to reduce MCP token bloat](https://thenewstack.io/how-to-reduce-mcp-token-bloat/) — Bill Doerrfeld's feature with industry leaders on keeping MCP use lean so coding agents aren't confused by bloated context, giving ten practical approaches. (not read: fetch limit)

### Reader favourites
- [GitHub is letting developers choose between Copilot and its biggest rivals](https://thenewstack.io/github-agent-hq/) — Pro+ and Enterprise subscribers can assign tasks to Claude, Codex or Copilot from a single dashboard and let them work asynchronously. (not read: fetch limit)
- [Liya Linux proves high performance doesn't require a command line](https://thenewstack.io/liya-linux-proves-high-performance-doesnt-require-a-command-line/) — Review of an Arch-based distribution with a customised Cinnamon desktop and a point-and-click installer. (not read: fetch limit)
- [Moltbook: Hype or the Singularity?](https://thenewstack.io/moltbook-the-singularity-or-hype/) — Argues the much-covered AI-agent social network says more about human prompt-writing and poor security than about intelligent agents. (not read: fetch limit)
- [50 years ago, a young Bill Gates took on the 'software pirates'](https://thenewstack.io/50-years-ago-a-young-bill-gates-took-on-the-software-pirates/) — History of the "Open Letter to Hobbyists" and the long fight between proprietary software and hobbyist sharing that fed into the open-source movement. (not read: fetch limit)
- [Why Kubernetes is retiring Ingress NGINX](https://thenewstack.io/kubernetes-to-retire-ingress-nginx/) — The Ingress NGINX controller is being retired in March 2026 with no drop-in replacement, so teams should start migration planning. (not read: fetch limit)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol for connecting agents to tools and data; its tool definitions and results are the source of the context bloat discussed. · area: ai-llm
- [ingress-nginx](https://github.com/kubernetes/ingress-nginx) — Kubernetes ingress controller being retired in March 2026. · area: devops-infra
- [Gateway API](https://gateway-api.sigs.k8s.io/) — Kubernetes' newer routing API and the usual migration target away from Ingress. · area: devops-infra
- [GitHub Agent HQ](https://thenewstack.io/github-agent-hq/) — GitHub dashboard for assigning work to Copilot, Claude or Codex agents. · area: ai-llm

## Worth learning next

- Migrating a cluster from Ingress NGINX to a Gateway API implementation: how routes, TLS and annotations map across.
- Measuring the tokens that MCP tool definitions cost per request, and patterns such as tool search or code mode that load tools on demand.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c333f9a97fd3fa)
