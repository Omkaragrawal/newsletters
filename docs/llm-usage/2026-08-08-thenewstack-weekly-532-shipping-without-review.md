---
title: "Shipping without review, and forcing a platform rethink"
source: "The New Stack"
date: 2026-08-08
topic: llm-usage
tags: [ai-generated-code, code-review, platform-engineering, api-design, mcp, ai-sre]
link: ""
gmail_thread: "19fe17cc4738f00d"
---

## Summary

The New Stack weekly update, issue 532. The lead pieces are about AI-written code outrunning human review: platform teams turning to AI bills of materials, runtime shields and fast, patchable platforms, and automated verification as a way to ship AI-generated code without a human-review bottleneck. Other reads cover Webflow redesigning its APIs for agents (from wrapping endpoints to intent-driven MCP tools), Anthropic's head of product on eval suites replacing PRDs, and two funding stories about context layers for agents (Modus's "context warehouse" and Mate Security's security context graph). The podcast argues teams should try building their own AI SRE before buying one. Every link in the mail is a HubSpot tracking redirect, so items are summarised from the issue text.

## Key takeaways

- When agents write more code than people can read, the control moves from human review to automated verification (tests, policy checks, runtime protection), plus an AI bill of materials recording which code and models were involved.
- Design agent-facing APIs around intents, not one tool per endpoint: Webflow moved from wrapping its REST endpoints to MCP tools shaped around what an agent is trying to do.
- At Anthropic, eval suites have replaced PRDs as the product spec: the expected behaviour is written as tests the model must pass.
- Give agents just enough context: startups are building curated context layers (warehouses, graphs) instead of dumping all enterprise data into prompts.
- SREs now debug systems they didn't write; Chronosphere's advice is to build an in-house AI SRE first, so you learn your own needs before buying one.
- Route routine work to smaller, cheaper models; most enterprises still don't.

## Links

### TNS essential reads

- AI-generated software is forcing yet another platform rethink — AI bills of materials, runtime shields and patchable platforms as AI code outpaces security controls. (not read: fetch limit)
- Shipping code without human verification — How automated verification lets teams ship AI-generated code without human review as the bottleneck. (not read: fetch limit)
- Designing APIs for agents — Webflow's shift from endpoint wrapping to intent-driven MCP design. (not read: fetch limit)
- The 24-hour experiment that helped Anthropic find its identity — Anthropic's head of product on evals replacing PRDs, coding as a strategic priority and what small teams can do. (not read: fetch limit)
- Modus's operandi: to give AI agents just the right amount of context — Modus leaves stealth with $10M for a context warehouse that hands agents only the enterprise data they need. (not read: fetch limit)
- Mate Security bets a context-first AI architecture can reinvent the SOC — $35M Series A for a security context graph feeding SOC agents. (not read: fetch limit)

### Podcast and quote

- Why your company should (try to) build its own AI SRE — Chronosphere's Sam Farid and Nate Heinrich on DIY before buying an AI SRE. (not read: fetch limit)
- Quote of the week on routing routine work to smaller models (Vladimir Beskorovainyi) — Linked article on enterprises failing to use smaller models for routine tasks. (not read: fetch limit)

## Packages and tools

- [OpenSearch](https://github.com/opensearch-project/OpenSearch) — Open-source search and analytics; a webinar pairs it with OpenTelemetry for service observability and agent evaluation · area: observability
- [OpenTelemetry](https://opentelemetry.io/) — Vendor-neutral traces, metrics and logs, proposed for monitoring AI agents too · area: observability
- [Tiger Data](https://www.tigerdata.com/) — Sponsor: Postgres extended for time-series with automatic partitioning and columnar storage · area: databases-orms

## Worth learning next

- Automated verification gates for AI-written code in CI (property tests, contract tests, policy as code).
- Designing MCP tools around user intents for an existing Node.js REST API.
- Writing evals as product specs for LLM features.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fe17cc4738f00d)
