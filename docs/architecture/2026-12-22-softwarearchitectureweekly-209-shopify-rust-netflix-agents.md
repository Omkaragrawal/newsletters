---
title: "Shopify's 90-Day Rust Rewrite, Sandboxing AI Agents at Netflix, Uber's 750 PB Cloud Migration and more in Architecture Weekly #209"
source: "Architecture Weekly"
date: 2026-12-22
topic: architecture
tags: [rust, strangler-fig, agent-security, mcp, postgres, migration]
link: "https://softwarearchitectureweekly.substack.com/p/shopifys-90-day-rust-rewrite-sandboxing"
gmail_thread: "1a29a7deb3811c16"
---

## Summary

Issue #209 of the curated architecture digest. Highlights: Shopify rewrote its Storefront Renderer in Rust in 90 days with AI agents using the Strangler Fig pattern, Netflix built its own platform to isolate and observe AI agents, and Uber moved 750 PB and 1.5M cores to GCP over three years. Follow-ups cover Cloudflare's open-sourced Rust inference engine, cheaper zero-data-loss Postgres replication at ClickHouse, Oblivious HTTP at Meta, architecture as code with FINOS CALM and PayPal's MCP gateway.

## Key takeaways

- AI agents make once-unaffordable rewrites viable, but the safe way is still incremental: Shopify replaced its Liquid storefront renderer piece by piece (Strangler Fig), about 20,000 PRs, for a 3x faster product.
- Zero-data-loss Postgres across AZs doesn't need three full servers: a tiny WAL-only receiver that fsyncs before the commit is acknowledged can replace the second standby.
- For enterprise MCP, put one gateway in front of all servers, carry the caller's identity through discovery and execution, and check access both at discovery and before each call (PayPal: ~200 servers, 3,318 tools, 3.6M calls).
- Big live migrations work zone by zone behind one namespace, with a single write primary per dataset and a routing service that hides the hybrid state from users (Uber).
- Oblivious HTTP splits knowledge: the relay knows who but not what, the gateway knows what but not who, so no single party can link a user to a request.
- Keeping architecture as versioned JSON Schema validated in CI (FINOS CALM) stops diagrams going stale and gives agents a cheap, reliable map of the system.

## Links

### Highlights

- [Making the internet faster: Shopify's 90-day Storefront Renderer rewrite in Rust](https://shopify.engineering/rust) — How Shopify used AI agents and the Strangler Fig pattern to rewrite its Liquid storefront renderer in Rust, about 20,000 PRs, ending 3x faster. (not read: from issue text)
- [Isolating, observing and controlling AI agents](https://netflixtechblog.com/isolating-observing-and-controlling-ai-agents-c8f6e4c505e7) — Netflix found off-the-shelf agent sandboxes insufficient and iterated to its own agent platform with centralised policy, identity, isolation and observability. (not read: from issue text)
- [How Uber Migrated 1.5 Million cores and 750 Petabytes of Datalake to the Cloud](https://www.uber.com/blog/uber-data-lake/) — A three-year, zone-by-zone move to GCP while production ran, using one namespace, a single write primary per dataset and a Routability Service. (not read: from issue text)

### Follow-up

- [Open-sourcing Infire: Lessons from building an inference engine in Rust](https://blog.cloudflare.com/open-sourcing-infire) — Cloudflare's own Rust inference engine for control over batching, memory and CUDA kernels, now open-sourced as a reference since it trails popular engines. (not read: from issue text)
- [Why Postgres synchronous replication doesn't have to cost 3x](https://clickhouse.com/blog/why-postgres-synchronous-replication-doesnt-have-to-cost-3x) — ClickHouse replaces the second standby with WalListener, a small container that receives and fsyncs WAL before commit acknowledgement. (not read: from issue text)
- [Oblivious HTTP (OHTTP): Raising the Bar for Privacy at Meta](https://engineering.fb.com/2026/12/10/security/oblivious-http-ohttp-raising-the-bar-for-privacy-at-meta/) — How WhatsApp and Messenger use OHTTP relays and gateways so no party sees both identity and request content. (not read: from issue text)
- [Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM](https://www.infoq.com/articles/architecture-as-code-finos-calm/) — Architectures, patterns and controls as versioned JSON Schema validated in CI, catching violations before a PR opens and grounding agents cheaply. (not read: from issue text)
- [PayPal MCP Gateway Handles 3.6M Tool Calls across Nearly 200 Servers](https://infoq.com/news/2026/12/paypal-mcp-gateway-tool) — One identity-aware gateway in front of ~200 MCP servers and 3,318 tools, with access checked at discovery and before each call. (not read: from issue text)

### From the author (paid)

- [How to build a Software Factory and not screw up. Part 3: Doing things right](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-ce5) — The Architecture.md, Conventions.md and ADR template used to keep AI agents from making bad architecture calls. (not read: from issue text)
- [How we built a production AI agent for tax compliance](https://softwarearchitectureweekly.substack.com/p/how-we-built-a-production-ai-agent) — Case study of a production compliance agent: tools, security model, observability and timeline. (not read: paywall)
- [Serverless got us to 50 clients. Then it started costing us.](https://softwarearchitectureweekly.substack.com/p/serverless-got-us-to-50-clients-then) — When serverless stopped being cost-effective as the client base grew. (not read: paywall)
- [What SOC2 actually checks: our controls, policies and evidence](https://softwarearchitectureweekly.substack.com/p/how-to-achieve-iso27001-and-soc2) — The controls, policies and evidence a SOC2 audit looked at in practice. (not read: paywall)
- [Can local LLMs replace Claude Code? €4,250 of hardware says…](https://softwarearchitectureweekly.substack.com/p/can-local-llms-replace-claude-code) — An experiment running local models on dedicated hardware as a coding-agent replacement. (not read: paywall)

## Packages and tools

- [Infire](https://blog.cloudflare.com/open-sourcing-infire) — Cloudflare's open-sourced LLM inference engine written in Rust. · area: ai-llm
- [FINOS CALM](https://www.infoq.com/articles/architecture-as-code-finos-calm/) — Common Architecture Language Model: architecture as code in JSON Schema, validated in CI. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org/) — Database whose synchronous replication cost is cut with a WAL-only receiver. · area: databases-orms

## Worth learning next

- Postgres synchronous replication settings (synchronous_commit, synchronous_standby_names) and what a WAL-only quorum member buys you on AWS across AZs.
- Strangler Fig migrations for a Node.js service: routing layer, shadow traffic and parity checks before cutover.
- Designing an identity-aware MCP gateway: per-call authorisation, audit logs and tool discovery filtering.

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/shopifys-90-day-rust-rewrite-sandboxing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29a7deb3811c16)
