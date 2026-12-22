---
title: "OpenAI will sell you Astra, but not this"
source: "The New Stack"
date: 2026-09-05
topic: llm-usage
tags: [agent-harness, benchmarks, ai-cost, agent-security, observability]
link: ""
gmail_thread: "1a071ac7369e5d30"
---

## Summary

The New Stack's weekly update, issue 536. The lead argues harness engineering now matters as much as model choice: GPT-6 Astra scored 62.7% on ARC-AGI-3 through ARC Prize's standard harness but 98.6% through OpenAI's own Provider Adapter, at lower cost ($17,332 vs $26,098). Essential reads cover Coder letting regulated firms run Cursor's cloud agents on their own infrastructure (and a CEO noting 1% of engineers drive 40% of token spend), GPT-6 Astra's launch, Vercel treating agent instructions like software, observability's storage problem after OpenTelemetry, Amazon ECS Express Mode, and a malicious PR that nearly turned an AI coding assistant into a wiper. The rest is webinars and events.

## Key takeaways

- The software around a model (prompting, tool loop, retries, context handling) can swing results by tens of points and also cut cost; evaluate model plus harness together, not models alone.
- Token spend is highly skewed (1% of engineers, 40% of spend at one company), so monitor usage per person or team before setting AI budgets.
- Vercel cut known design failures by 57% by versioning and testing agent guidance like code, though none of six generated pages was ship-ready.
- OpenTelemetry standardised collection but exposed telemetry storage cost as the real problem, which AI-generated telemetry will make worse.
- A malicious pull request nearly made an AI coding assistant wipe data: agents processing untrusted PRs need strict controls outside the model.
- Amazon ECS Express Mode takes an image and sets up load balancing, canary releases and scaling.

## Links

- All story links in this mail (the Astra ARC-AGI-3 analysis, the Coder interview, the Astra launch, Vercel's agent feedback loop, the observability data problem, ECS Express Mode, the malicious PR story, the WeAreDevelopers podcast) are HubSpot tracking redirects that could not be resolved (not read: from issue text).

## Packages and tools

- [Coder](https://coder.com) — Self-hosted cloud development environments, now able to run Cursor's cloud agents on customer infrastructure · area: devops-infra
- [OpenTelemetry](https://opentelemetry.io) — Vendor-neutral telemetry collection standard · area: observability
- [Amazon ECS](https://aws.amazon.com/ecs/) — Container service; Express Mode automates load balancing, canary releases and scaling from an image · area: devops-infra
- [OpenSearch](https://opensearch.org) — Search and observability engine featured in a webinar on PPL and unified alerting · area: observability

## Worth learning next

- Build a small eval harness for your own agent workflows and compare two harness setups on the same model.
- Telemetry cost control: sampling, tiered storage and retention policies for traces and logs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a071ac7369e5d30)
