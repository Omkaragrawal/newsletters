---
title: "AI SRE: what is it, how could it change on-call – and does it work?"
source: "The Pragmatic Engineer"
date: 2026-10-27
topic: devops-observability
tags: [incident-response, on-call, sre, multi-agent, knowledge-graphs, agent-memory]
link: "https://newsletter.pragmaticengineer.com/p/ai-sre"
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

## Worth learning next

- Building a small incident-investigation agent over your own observability stack (CloudWatch/Grafana logs and deploy history via MCP tools), with a separate verifier step.
- Modelling a service dependency graph that both humans and agents can query during incidents.
