---
title: "AI SRE: what is it, how could it change on-call – and does it work?"
source: "The Pragmatic Engineer"
date: 2026-10-27
topic: devops-observability
tags: [incident-response, on-call, sre, multi-agent, knowledge-graphs, agent-memory]
link: "https://newsletter.pragmaticengineer.com/p/ai-sre"
gmail_thread: "1a17e2dfc12c0f91"
---

## Summary

A deep dive into "AI SRE" tooling, based on conversations with Rootly, incident.io and ResolveAI plus examples of in-house builds at Monzo, OpenAI, Stripe and Google. The driver is simple reliability maths: incident rate = change rate x failure probability, and AI agents have roughly doubled change rate, with out-of-hours pages nearly doubling too. Today these tools mostly speed up incident investigation inside Slack rather than autonomously fixing production; the article covers agent architecture, the "context layer", accuracy techniques and what changes for on-call engineers.

## Key takeaways

- What they actually do: after an alert fires, an orchestrator fans out sub-agents across alert details, dashboards, runbooks and logs, so the on-call engineer joins the incident channel to a summary instead of doing the "shovel work".
- ResolveAI rebuilt its agent three times: scripted prompt pipeline (2024, broke on unusual incidents), single agent with a knowledge graph (2025, hit context rot, self-confirmation of its first hypothesis, no memory), then a multi-agent system (2026) with independent Investigator, Verifier and Communicator roles.
- Typical flow: trigger -> orient (recent deploys, feature flags, telemetry) -> fan out parallel hypotheses -> verify adversarially -> report in Slack -> humans steer -> hand off mitigation to a person or coding agent.
- Context layer = knowledge graph (services, data stores, cloud resources, deployments, runbooks, past incidents) + memory ("payments latency is usually the connection pool") + tools/MCP connectors. Rootly quarantines memory notes that get contradicted to avoid stale guidance.
- Data access is the trust problem: useful agents need telemetry, code and sometimes sanitised prod data, which is why many mid-size and larger companies build in-house. Google's ProdAgent only suggests MCP-exposed actions with policy enforcement and audit trails; OpenAI's Sevbot never executes mitigations unprompted.
- Remediation is split: incident.io hands context to engineers' own coding agents, ResolveAI writes small PRs, Rootly aims for agent-judged auto-merge (currently all human-approved). Expect fewer but harder pages and a deskilling risk; incident simulations help.

## Links

- [Introducing Azure SRE Agent](https://techcommunity.microsoft.com/blog/azurepaasblog/introducing-azure-sre-agent/4414569) — Microsoft's announcement of its Azure SRE Agent at BUILD, which came with a demo of the agent fixing an incident autonomously; the article uses it as an example of flashy AI SRE marketing (summary from the article)
- [Rootly Atlas](https://docs.rootly.com/ai/atlas/overview) — Rootly's docs for Atlas, the context layer behind its AI SRE: service facts, memory, AI connectors and private agents feeding investigations in Slack, Teams, web, mobile and its Chat API, plus setup and access settings.
- [incident.io Nexus](https://docs.incident.io/nexus/overview) — incident.io's docs for Nexus, its model of a company's systems, team operations and failure patterns built from the service catalog, past incidents, code and telemetry; code and telemetry sources need its Investigations product.
- [ResolveAI HiveMind](https://resolve.ai/product/overview) — ResolveAI's product page for its AI SRE agents, which pick up alerts and incidents using a live model of production and a shared memory, plus its own SRE-1 model and customer claims of faster investigations.
- [Building Agent Chip](https://monzo.com/blog/building-agent-chip) — Monzo describes its in-house agent, available in Slack, Linear, GitHub and locally, which writes about 10% of merged PRs and runs 1,800+ tasks a day; building it in-house kept security guardrails and model choice under Monzo's control, and it has an incident-response mode.
- [Building an AI observability agent: lessons from the trenches (Stripe, O11yCon 2026)](https://www.honeycomb.io/resources/conference-talks/building-an-ai-observability-agent-lessons-from-the-trenches-stripe-o11ycon-2026) — Stripe's conference talk on its incident investigation agent: context-window limits, why humans still finish the last stretch of an investigation, and using Honeycomb's MCP server to speed up on-call work.

## Packages and tools

- [Rootly](https://rootly.com/) — Incident management platform with an AI SRE that investigates alerts in Slack and aims for agent-judged auto-merge of fixes · area: observability
- [incident.io](https://incident.io/) — Incident management platform whose agent orchestrates sub-agents inside incident channels and hands context to engineers' coding agents · area: observability
- [ResolveAI](https://resolve.ai/) — AI SRE vendor that rebuilt its agent three times, ending with separate Investigator, Verifier and Communicator agents; it can write small PRs · area: observability
- [Azure SRE Agent](https://techcommunity.microsoft.com/blog/azurepaasblog/introducing-azure-sre-agent/4414569) — Microsoft's AI agent for operating Azure workloads and responding to incidents · area: devops-infra
- [Uptime Labs](https://www.uptimelabs.io/) — Incident response simulation platform, suggested to keep on-call skills sharp as agents take over investigation · area: observability
- [Honeycomb](https://www.honeycomb.io/) — Observability platform; its MCP server lets agents such as Stripe's query telemetry during incidents · area: observability
- [Datadog](https://www.datadoghq.com/) — Monitoring platform named as a telemetry source AI SRE agents connect to · area: observability
- [Sentry](https://sentry.io/) — Error tracking service named as a data source for investigation agents · area: observability
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal coding agent, mentioned alongside its internal ProdAgent · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent; AI SRE tools hand mitigation work to it via plugins · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, another target for AI SRE hand-offs · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for exposing tools and data to agents; Google's ProdAgent only suggests actions exposed through MCP with policy checks and audit trails · area: ai-llm

## Worth learning next

- Building a small incident-investigation agent over your own observability stack (CloudWatch/Grafana logs and deploy history via MCP tools), with a separate verifier step.
- Modelling a service dependency graph that both humans and agents can query during incidents.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/ai-sre
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17e2dfc12c0f91)
