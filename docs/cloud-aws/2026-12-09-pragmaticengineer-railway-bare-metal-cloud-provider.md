---
title: "Building a bare-metal cloud provider with 48 people: Railway"
source: "The Pragmatic Engineer"
date: 2026-12-09
topic: cloud-aws
tags: [bare-metal, cloud-infrastructure, formal-verification, incident-response, engineering-culture]
link: "https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider"
gmail_thread: "1a25ba6342764b29"
---

## Summary

Podcast takeaways from Railway's founder on how a team of under 50 runs its own bare-metal cloud for over 5 million users. Topics include the economics of leaving GCP for owned racks, designing fully redundant hardware so no engineers are needed on site, a shift to Rust with formal verification, lessons from an October security breach, and how the team onboards and works with AI agents.

## Key takeaways

- Server payback: conventional wisdom says about 4 years, but at Railway's pricing it was about 2.5 months (longer now as hardware prices rise); repeated GCP outages triggered the move.
- Racks are designed with double or triple redundancy (NICs, PSUs, storage) so data centres run remotely; pulling a live production cable caused no impact.
- About 70% of Railway users are now AI agents (5% in January), helped by a Stack Overflow-style public support forum that models were trained on.
- Rust is preferred because the compiler catches more errors inside the agent validation loop; they verify distributed systems with TLA+, Stateright and Antithesis, including a custom Rust filesystem (NVMe write, peer quorum, then NAS copy).
- After the breach: continuously attack your own code with models before attackers do, strip unnecessary access, and prefer broad public disclosure.
- Systems at hypergrowth companies now need to last 6-9 months for 1-2 orders of magnitude of growth (versus 18 months before); write many more tests since they are nearly free. Standout engineers show taste, structure and agency.

## Links

- [Ramp Rate top 100](https://ramp.com/ramp-rate-top-100) — Ramp's 2026 ranking of the 100 fastest-growing software vendors by the change in share of US businesses paying for them on its platform, led by Anthropic, with Railway at number 11.
- [Central Station](https://station.railway.com/) — Railway's community hub, where users ask questions, give product feedback, browse the roadmap and templates, and can earn bounties for helping others.
- [Getting to Yes](https://www.amazon.com/dp/0395631246/) — Classic book on principled negotiation, one of the guest's recommendations. (summary from the article)
- [Designing Data-Intensive Applications](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/) — Martin Kleppmann's 2017 O'Reilly book on building scalable, reliable, maintainable data systems, weighing databases, batch and stream processors and message brokers against each other and explaining the distributed-systems ideas behind them.
- [Clean Code](https://www.oreilly.com/library/view/clean-code-a/9780136083238/) — Robert C. Martin's 2008 handbook on writing readable code: principles for naming, functions, classes, formatting, error handling and tests, case studies that refactor messy code, and a closing list of code smells.
- [Code Complete](https://www.oreilly.com/library/view/code-complete-2nd/0735619670) — Steve McConnell's practical guide to software construction (2nd edition, 2004), covering low-complexity design, collaborative development, defensive programming, safe refactoring and debugging.
- [Railway's Metal migration announcement](https://railway.com/changelog/2025-06-27-metal-migration-complete) — Railway's June 2025 changelog announcing that all workloads now run on its own Railway Metal hardware, alongside a gradual move to the Railpack builder, a refreshed pay-per-use pricing page with cheaper egress and storage, and a new affiliate programme.
- [Railway Metal Gen 2](https://blog.railway.com/p/railway-metal-gen-2) — Announces the second generation of Railway's own hardware, with more compute, faster networking and more storage rolling out across regions, and says Metal prices have not risen while bills fell thanks to lower egress costs.
- [Railway's October security incident report](https://blog.railway.com/p/incident-report-october-security-incident) — Railway's postmortem of an October 2026 attack where chained exploits let an attacker decrypt environment variables for up to about 1.85% of workspaces, apparently hunting AI provider keys; it covers halted builds, credential rotation, session resets, hardening and refunds of about $740,000 in stolen token spend.
- [Simplifying developer testing through SLATE](https://www.uber.com/us/en/blog/simplifying-developer-testing-through-slate/) — Uber describes short-lived test environments that run a developer's service end to end against production dependencies, using tenancy-based routing and data isolation (test accounts, tenancy-aware Kafka) instead of a shared staging environment.
- [Railway live stats](https://railway.com/stats) — Railway's live usage page, showing running totals of users (over 5 million), services and deploys, plus 30-day request and log counts.
- [Jake Cooper's post on turning off Google Cloud](https://x.com/JustJake/status/1956485183638737234) — The founder's post on X about shutting down the last Google Cloud machines. (summary from the article)
- [Jake Cooper's post on working weekends](https://x.com/JustJake/status/1933589205034442797) — The founder's post on X arguing against weekend work. (summary from the article)
- [Railway for Agents](https://docs.railway.com/agents) — Explains how to let AI coding agents deploy and run Railway services through its CLI, hosted MCP server and agent skills, with a one-command setup and guidance on when to use each.

## Packages and tools

- [Railway](https://railway.com/) — Deployment platform running on its own bare-metal fleet for over 5 million users. · area: devops-infra
- [Railway MCP](https://docs.railway.com/agents) — MCP server and agent integrations for driving Railway from coding agents. · area: ai-llm
- [Stateright](https://github.com/stateright/stateright) — Rust model checker for verifying distributed systems, used by Railway. · area: testing
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html) — Formal specification language Railway uses to verify system designs. · area: testing
- [Antithesis](https://antithesis.com/) — Deterministic simulation testing platform for finding bugs in distributed systems. · area: testing
- [PostgreSQL](https://www.postgresql.org/) — Relational database Railway provisions for users. · area: databases-orms
- [Redis](https://redis.io/) — In-memory data store offered on the platform. · area: databases-orms
- [Cadence](https://cadenceworkflow.io/) — Workflow orchestration engine listed in the episode's technologies. · area: messaging-queues
- [Temporal](https://temporal.io/) — Durable workflow orchestration platform, a Cadence successor. · area: messaging-queues
- [Go](https://go.dev/) — Language in Railway's original backend stack. · area: runtime
- [TypeScript](https://www.typescriptlang.org/) — Language in Railway's original stack. · area: runtime
- [Rust](https://www.rust-lang.org/) — Language Railway is moving towards and that the founder would start with today. · area: runtime
- [Envoy](https://www.envoyproxy.io/) — L7 proxy listed among the technologies. · area: http-networking
- [Google Cloud](https://cloud.google.com/) — The cloud Railway left for its own racks. · area: devops-infra
- [Amazon Web Services](https://aws.amazon.com/) — Cloud whose console inspired Railway's dashboard. · area: devops-infra
- [OpenCode](https://opencode.ai/) — Open-source coding agent listed in the references. · area: ai-llm
- [Fireworks AI](https://fireworks.ai/) — Hosted AI inference provider listed in the references. · area: ai-llm
- [M3](https://m3db.io/) — Distributed metrics database (originally from Uber, now Chronosphere). · area: observability

## Worth learning next

- Cloud versus bare-metal cost modelling (payback period, utilisation, redundancy overhead).
- Deterministic simulation testing and TLA+ basics for distributed backend components.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25ba6342764b29)
