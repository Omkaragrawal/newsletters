---
title: "The New Stack Weekly #528: OpenAI, Meta, and Anthropic are competing on price"
source: "The New Stack"
date: 2026-07-11
topic: ai-engineering
tags: [ai-pricing, ai-industry, agent-platform, ai-productivity, supply-chain-security, digest]
link: "https://info.thenewstack.io/tns-weekly-update-528"
gmail_thread: "19f5148f722dbf23"
---

## Summary

The New Stack's weekly digest leads with Matt Burns on launch fatigue: Grok 4.5, GPT-5.6 and Meta's first paid model all landed in one week, and the common pitch was the same work for fewer tokens and dollars. Other reads cover who controls runtime, state and policy for desktop work agents (ChatGPT Work against Claude Cowork), why more AI-generated code is not the same as productivity, a five-minute SBOM check for hardened container images, and infrastructure data as a guardrail for agentic operations. The rest is webinar and event promos.

## Key takeaways

- When every frontier lab competes on price per task, the labs that spent most to reach the frontier have the most to lose; for builders, model choice increasingly comes down to cost for equivalent work.
- For work agents, the important question is not the assistant's persona but who owns the runtime, the state and the policy, and what you can take back if you leave a vendor.
- Leaders quoted say shipping 10x more code with agents is not productivity unless customer outcomes improve; individual engineers now act like front-line managers of agents.
- A quick SBOM look at a "hardened" container image can expose missing components and limited transparency before you trust it.
- Agent-driven infrastructure changes need an accurate source of truth for infrastructure data, or siloed data turns automation into outages.

## Links

- [OpenAI, SpaceXAI and Meta price war](https://thenewstack.io/openai-spacexai-meta-price-war) — The lead story on the week's model launches converging on cheaper tokens rather than new capabilities. (not read: fetch limit)
- [AI agent control planes](https://thenewstack.io/ai-agent-control-planes/) — Compares how OpenAI, Microsoft and Anthropic handle agent runtime, state and policy, and what users can take back. (not read: fetch limit)
- [AI engineering productivity](https://thenewstack.io/ai-engineering-productivity/) — Engineering leaders on why code volume from agents doesn't equal productivity. (not read: fetch limit)
- [SBOM sniff test for hardened images](https://thenewstack.io/sbom-sniff-test-hardened-images/) — How a quick SBOM review reveals gaps in hardened container images and avoids a false sense of security. (not read: fetch limit)

## Packages and tools

- [NetBox](https://github.com/netbox-community/netbox) — Infrastructure source-of-truth tool, pitched as data guardrails for infrastructure agents. · area: devops-infra
- [OpenSearch](https://opensearch.org/) — Open-source search and observability stack, featured in a webinar on monitoring AI agents. · area: observability
- [OpenTelemetry](https://opentelemetry.io/) — Telemetry standard paired with OpenSearch for agent observability. · area: observability

## Worth learning next

- Generating and reading an SBOM for your own Node.js Docker images (Syft, Trivy).
- Comparing cost per completed task across models instead of price per token.

## Source

- Issue on the web: https://info.thenewstack.io/tns-weekly-update-528
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5148f722dbf23)
