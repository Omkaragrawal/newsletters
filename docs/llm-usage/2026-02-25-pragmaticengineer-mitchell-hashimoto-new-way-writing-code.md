---
title: "Mitchell Hashimoto's new way of writing code"
source: "The Pragmatic Engineer"
date: 2026-02-25
topic: llm-usage
tags: [ai-coding-agents, open-source, career-growth, hiring, git, devops]
link: "https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto"
gmail_thread: "19c95b6f35ffdb3b"
---

## Summary

Podcast episode with HashiCorp co-founder and Ghostty creator Mitchell Hashimoto, summarised as nine observations. It covers how Vagrant and Terraform came about, why HashiCorp's first commercial product failed before the open-core pivot to selling single products like Vault, a near-acquisition by VMware, his view of the cloud providers, and how AI agents changed his daily work, open source contribution norms, version control and hiring.

## Key takeaways

- Keep an agent always working on something useful: "If I'm coding, I want an agent planning. If they're coding, I want to be reviewing." Kick off research, edge-case analysis or library comparisons before stepping away.
- For AI-sceptical engineers, start by delegating research (library comparisons, edge cases, deep dives), not code; in his written journey he also reproduced his own past commits with agents to learn their limits, and invests in AGENTS.md and scripts so agents can verify their own work.
- Open source is moving from "default trust" to "default deny" because AI makes plausible but wrong contributions cheap.
- Agents create so much churn (branches, merge-queue pressure, repo growth) that Git and GitHub may need a "Gmail moment": never delete, archive everything.
- Terraform won the infrastructure-as-code market despite being about seventh to market, through community, conferences and developer experience, not timing.
- HashiCorp's first product (Atlas) failed because it required buying the whole stack, which no single budget owner could approve; selling individual products like Vault worked.
- His best hires had "boring", invisible backgrounds: no social media, no public GitHub, nine-to-five engineers who context-switch the least.

## Links

- [How I adopted AI (My AI Adoption Journey)](https://mitchellh.com/writing/my-ai-adoption-journey) — Hashimoto's stages: moving from chat to agents that read files and run programs, reproducing his own commits to learn agent limits, starting agents in the last 30 minutes of the day for research and triage, delegating well-suited tasks with notifications off, and engineering the harness (AGENTS.md, verification scripts) so one agent is always running on genuinely useful work.
- [Ghostty](https://ghostty.org) — Hashimoto's terminal emulator project discussed in the episode. (not read: fetch limit)
- [How AWS S3 is built](https://newsletter.pragmaticengineer.com/p/how-aws-s3-is-built) — Episode with AWS's S3 leader on achieving durability and correctness at the scale of 500+ trillion objects with formal methods and continuous auditing, designing for constant failure.
- [Real-world engineering challenges: building Cursor](https://newsletter.pragmaticengineer.com/p/cursor) — Interview-based deep dive on Cursor's stack; for example it keeps its code index current without storing source by comparing client and server Merkle trees every few minutes and re-indexing only changed files.
- [Lobsters](https://lobste.rs) — Link-aggregation community mentioned in the episode. (not read: fetch limit)

### Related Pragmatic Engineer deep dives

- [AI Engineering in the real world](https://newsletter.pragmaticengineer.com/p/ai-engineering-in-the-real-world) — Profiles seven software engineers who moved into AI engineering: what they build, stacks and onboarding; e.g. one HR-tech engineer shipped comment summarisation on AWS Bedrock and PostgreSQL in two months versus an agency's 6-9 month quote. (not read: paywall)
- [The AI Engineering stack](https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack) — Book excerpt arguing AI engineering grew from ML engineering but focuses on adapting and evaluating existing models, with a three-layer stack (application, model development, infrastructure) where the application layer grew most after 2023.
- [The Pulse #64: Pressure on commercial open source to make more money](https://newsletter.pragmaticengineer.com/p/the-pulse-64) — Frames HashiCorp's switch to a restrictive licence as a push for revenue and against competitors' cloud offerings, and asks whether such moves make commercial open source more or less sustainable. (not read: paywall)
- [How Linux is built with Greg Kroah-Hartman](https://newsletter.pragmaticengineer.com/p/how-linux-is-built-with-greg-kroah) — The kernel's nine-week cycle (a two-week merge window, then seven weeks of fixes only), patches emailed to subsystem maintainers and up to Torvalds, with about 4,000 contributors a year.

## Packages and tools

- [Ghostty](https://github.com/ghostty-org/ghostty) — Fast, native terminal emulator written in Zig, with libghostty as an embeddable core. · area: cli-terminal
- [Vagrant](https://developer.hashicorp.com/vagrant) — Reproducible development VMs; born from wasted setup time at a consultancy. · area: devops-infra
- [Terraform](https://www.hashicorp.com/en/products/terraform) — Infrastructure-as-code tool that won a crowded market on developer experience. · area: devops-infra
- [Vault](https://www.hashicorp.com/en/products/vault) — Secrets management; the single product that made HashiCorp's business work. · area: security
- [Consul](https://www.hashicorp.com/en/products/consul) — Service discovery and service mesh. · area: devops-infra
- [Nomad](https://www.hashicorp.com/en/products/nomad) — Workload scheduler and orchestrator. · area: devops-infra
- [Packer](https://www.hashicorp.com/en/products/packer) — Builds machine images from templates. · area: devops-infra
- [Zig](https://ziglang.org) — Systems language Ghostty is written in. · area: runtime
- [Kitty](https://sw.kovidgoyal.net/kitty) — GPU-based terminal emulator mentioned as an alternative. · area: cli-terminal
- [Alacritty](https://alacritty.org) — GPU-accelerated terminal emulator mentioned as an alternative. · area: cli-terminal
- [Gas Town](https://github.com/steveyegge/gastown) — Steve Yegge's multi-agent orchestration environment for coding agents. · area: ai-llm

## Worth learning next

- Build verification scripts and AGENTS.md rules for your own repo so an agent can check its work, then try running one background agent for research while you code.
- Read about merge queues and monorepo Git scaling, since agent-driven churn stresses both.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c95b6f35ffdb3b)
