---
title: "Model triage is the new AI skill"
source: "The New Stack"
date: 2026-06-13
topic: llm-usage
tags: [model-routing, ai-cost, claude, supply-chain-security, junior-developers, digest]
link: ""
gmail_thread: "19ec118499ac82fb"
---

## Summary

The New Stack's weekly update #524 leads with Matt Burns arguing that Claude Fable 5's mix of capability and price makes model selection the key AI skill: one coding test cost about $9 on Fable against $1.50 on GPT-5.5, so effective users plan, orchestrate and review with Fable and hand the bulk of the work to models costing a tenth as much. The essential reads cover Chainguard's scan of 52,000 open-source packages for "greyware", a Linux Foundation report on AI-driven hiring in Europe as junior roles shrink, lakeFS's governed data service for agents, user complaints about Fable's guardrails and burn rate, "loop engineering" in Claude Code and Codex, AWS Graviton5 with formally verified VM isolation, and why ops platforms matter for agentic AI. A podcast explains why Block gave its Goose agent to the Linux Foundation's Agentic AI Foundation.

## Key takeaways

- Don't run the most capable model by default: use the frontier model to plan, orchestrate and review, and route execution to models about 10x cheaper; with Fable leaving subscription plans on June 23, routing discipline becomes a cost control for everyone.
- "Greyware" packages pass standard security checks yet still steal credentials, harvest API keys or phone home; scanning for behaviour, not just known CVEs, is needed when pulling open-source dependencies.
- Agents writing to production data need isolation and governance: lakeFS's approach uses isolated sandboxes, branch-scoped credentials and audit trails.
- Loop engineering, designing automated agent workflows instead of prompting turn by turn, is how the Claude Code lead now works.
- Entry-level roles are changing rather than vanishing: AI now does much of the work juniors used to learn on, while a Linux Foundation report finds AI fuelling a 27% rise in European tech hiring.
- AWS Graviton5 is GA with 192 cores, about 35% faster ML inference and a formally verified Nitro Isolation Engine for VM isolation.

## Links

All links in this issue go through HubSpot tracking redirects; items are listed by title.

### Lead story

- Claude Fable costs $9 for one coding test. GPT-5.5 costs $1.50. Model triage is the new AI skill (Matt Burns) — Why routing work across models by cost and capability now separates effective AI users from expensive ones. (not read: failed)

### TNS essential reads

- "Don't just grab random stuff off the internet": What Chainguard found in 52,000 open-source packages — Chainguard's new scanner blocks greyware packages that pass checks but exfiltrate secrets. (not read: failed)
- "AI is disrupting everything": Where do entry-level tech jobs go now? — A Linux Foundation report on a 27% AI-driven rise in European tech hiring alongside shrinking junior roles. (not read: failed)
- "The manual model breaks": What happens when agents write to production data — lakeFS launches an agentic data service with isolated sandboxes, branch-scoped credentials and audit trails. (not read: failed)
- Fable 5: Guardrails and burn rate are annoying users, who say it's still better than Opus 4.8 — Early users praise benchmarks but question usage limits and data retention. (not read: failed)
- The Anthropic leader who built Claude Code says he ditched prompting — now he just writes loops — How loop engineering is reshaping use of Claude Code and Codex. (not read: failed)
- AWS can now mathematically prove your VMs are isolated — Graviton5 GA with 192 cores and a formally verified Nitro Isolation Engine. (not read: failed)
- Why agentic AI makes the ops platform the most important layer in the enterprise — Argues enterprise AI stalls because hybrid cloud operations can't keep up. (not read: failed)

### TNS Makers

- Why Block handed Goose to the Linux Foundation — Interview with Manik Surtani, CTO of the new Agentic AI Foundation, on moving Block's coding agent to neutral governance. (not read: failed)

## Packages and tools

- [Goose](https://github.com/block/goose) — Block's open-source coding agent, now under the Agentic AI Foundation · area: ai-llm
- [lakeFS](https://lakefs.io/) — Git-like version control for data lakes, now with a governed data service for AI agents · area: databases-orms
- [Chainguard](https://www.chainguard.dev/) — Secure container images and package scanning, including greyware detection · area: security

## Worth learning next

- Building a model router in a Node.js agent service: planner on a frontier model, workers on cheaper ones, with cost tracking
- Behaviour-based dependency scanning (install scripts, network calls) for npm supply-chain safety

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ec118499ac82fb)
