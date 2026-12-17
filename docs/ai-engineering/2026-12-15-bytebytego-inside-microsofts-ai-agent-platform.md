---
title: "Inside Microsoft's AI Agent Platform"
source: "ByteByteGo"
date: 2026-12-15
topic: ai-engineering
tags: [ai-agents, sandboxing, agent-security, postgres, prompt-optimization, azure]
link: "https://blog.bytebytego.com/p/inside-microsofts-ai-agent-platform"
gmail_thread: "1a27a8d9bc355226"
---

## Summary

Based on interviews with four Microsoft leaders at Ignite 2026, the article walks through the four layers needed to run agents at scale, using a travel-approval agent as the running example: a sandbox where the agent runs, a network layer that checks every tool call, a database that handles bursty agent writes and records which agent changed what, and an improvement loop that optimizes prompts and harnesses against an eval set. The common thread is that controls sit outside the agent, where a tricked agent can't change them.

## Key takeaways

- Put every control outside the agent: OS-level sandbox rules, network policy applied after traffic leaves the sandbox, per-agent identity on database writes, and a fixed eval set; a system-prompt rule like "never upload files" is not a control.
- Pick the lightest isolation that covers the risk: process containers share the host kernel (container escape risk), micro VMs have their own kernel; pre-warmed VM pools hide cold-start time.
- Identify agents by workload identity (short-lived certificates), not IP address, because sandbox addresses get reused within seconds.
- A route for write-heavy Postgres: HorizonDB sends the WAL record straight to a log service across three zones (one hop, sub-millisecond commit) and moves page rebuilding to storage servers, making the primary nearly stateless and failover under 5 seconds.
- Treat agents as an insider risk in the database: give each its own identity and logs, cap concurrent work with admission control, and let it practise on a clone.
- Harness optimization extends prompt optimization: the loop can rewrite tool descriptions, skills, context or the model, scoring each change on the eval set (Foundry's example went from 0.692 to 0.885).

## Links

### References

- [Ignite 2026: Building the frontier ecosystem (Microsoft)](https://blogs.microsoft.com/blog/2026/11/17/ignite-2026-building-the-frontier-ecosystem/) — Microsoft's Ignite 2026 overview post that frames the agent platform announcements. (not read: from issue text)
- [Designing agent-first platforms: What changes when agents do the work (Azure)](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/) — Azure post on what a platform needs once agents do the work, the source for the "one system, one stack" view. (not read: from issue text)
- [The agent optimization loop and how we built it in Foundry](https://commandline.microsoft.com/the-agent-optimization-loop-and-how-we-built-it-in-foundry/) — How Foundry's optimizer changes prompts, skills, tools and model settings, with the approver example scoring 0.692 to 0.885. (not read: from issue text)
- [E2B](https://e2b.dev/) — A vendor that provides sandboxes for running agents, given as an example of a single-layer provider. (not read: from issue text)
- [Microsoft Execution Containers: Policy-driven containment for AI agents](https://blogs.windows.com/windowsdeveloper/2026/10/07/microsoft-execution-containers-policy-driven-containment-for-ai-agents/) — Windows 11 containment that lets developers list the folders and hosts an agent may touch and blocks the rest. (not read: from issue text)
- [Run models and agents on your own Kubernetes clusters: AKS at Ignite 2026](https://techcommunity.microsoft.com/blog/appsonazureblog/run-models-and-agents-on-your-own-kubernetes-clusters-aks-at-microsoft-ignite-20/4573912) — AKS announcements, including a pre-warmed sandbox pool in preview. (not read: from issue text)
- [Microsoft Ignite 2026: Building Windows for the next era of work](https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/) — Windows announcements: local coding models on builder PCs, Copilot's router and AI-driven vulnerability fixing. (not read: from issue text)
- [Introducing Agent Grid](https://techcommunity.microsoft.com/blog/azurenetworkingblog/introducing-agent-grid/4573407) — Identity-based network security for agents: Azure-managed components capture traffic outside the sandbox, verify workload identities and route connections through inspection services that apply central policies on destinations, MCP tool calls and content, with no agent code changes.
- [Introducing Azure Catalyst](https://azure.microsoft.com/en-us/blog/introducing-azure-catalyst-agentic-modernization-and-new-ai-infrastructure-innovations/) — Agents that inventory, plan and modernize legacy .NET and Java apps for the cloud. (not read: from issue text)
- [Supporting ChatGPT on PostgreSQL in Azure](https://techcommunity.microsoft.com/blog/ADforPostgreSQL/supporting-chatgpt-on-postgresql-in-azure/4490247) — How OpenAI's Postgres write load grew over 10x in a year and splittable workloads moved to Cosmos DB. (not read: from issue text)
- [HorizonDB: PostgreSQL for enterprises, developers, and agents on Azure and Fabric](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498) — Announces general availability of a cloud-native Postgres service for databases up to 128 TB, zone-resilient by default, with sub-millisecond commits and failover under five seconds.
- [What's new in databases at Microsoft Ignite 2026](https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764) — Database announcements, including a database agent in preview that recommends and can apply changes like indexes. (not read: from issue text)

### Elsewhere

- [Continuous improvement comes to Microsoft Foundry](https://azure.microsoft.com/en-us/blog/continuous-improvement-comes-to-microsoft-foundry/) — The Foundry announcement cited alongside the optimizer screenshots. (not read: from issue text)

## Packages and tools

- [E2B](https://e2b.dev/) — Cloud sandboxes for running agent code · area: devops-infra
- [Azure HorizonDB](https://techcommunity.microsoft.com/blog/adforpostgresql/horizondb-postgresql-for-enterprises-developers-and-agents-on-azure-and-fabric/4573498) — Cloud-native Postgres with a separate log service and page servers · area: databases-orms
- [Azure Cosmos DB](https://azure.microsoft.com/en-us/products/cosmos-db) — Sharded multi-model database that took OpenAI's splittable workloads · area: databases-orms
- [Microsoft Foundry](https://azure.microsoft.com/en-us/products/ai-foundry) — Agent platform with an optimizer for prompts, skills, tools and models · area: ai-llm
- [Agent Grid](https://techcommunity.microsoft.com/blog/azurenetworkingblog/introducing-agent-grid/4573407) — Identity-based network policy for agent traffic on Azure · area: security
- [GitHub Copilot](https://github.com/features/copilot) — Coding assistant whose router can send routine tasks to a local model (preview) · area: ai-llm

## Worth learning next

- Firecracker micro VMs and gVisor as agent sandboxes
- SPIFFE/SPIRE workload identity and mTLS between services
- Building an eval-driven optimization loop for an LLM feature

## Source

- Issue on the web: https://blog.bytebytego.com/p/inside-microsofts-ai-agent-platform
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27a8d9bc355226)
