---
title: "The New Stack Weekly #527: AWS, Google, and Microsoft walk into a session"
source: "The New Stack"
date: 2026-07-04
topic: cloud-aws
tags: [agent-runtime, sandboxing, microvms, open-source-security, spec-driven-development, digest]
link: "https://info.thenewstack.io/tns-weekly-update-527"
gmail_thread: "19f2d36d4b5d56a0"
---

## Summary

This week's lead story: the big clouds and Anthropic are rebuilding agent runtimes around the session instead of the request, and they differ mainly on how they isolate it (per-session microVMs, per-session sandboxes, or a separate sandbox only for untrusted code). Other items cover Akrites, a new Linux Foundation body for fixing open source vulnerabilities before attackers do; Codeplain's case for regenerating code from specs instead of maintaining it; Cursor's acqui-hire of the open-source assistant Continue; how OpenClaw and Hermes differ as agent harnesses; why AI incident response needs more than MCP; debugging probabilistic LLM pipelines; and a career piece on permissionless ownership.

## Key takeaways

- Agents are stateful, long-running and often run untrusted code, so runtimes now treat the session as the unit of compute: AWS AgentCore gives each session its own Firecracker microVM and routes requests back by session ID, then wipes the VM when it ends.
- Isolation choices differ: Microsoft Foundry creates a VM-isolated sandbox per session with its own Entra identity; Google keeps request-style scaling for the reasoning loop and sends only untrusted code to a sandbox, with state stored outside; Anthropic splits an agent into a session log, a near-stateless harness and a sandbox (microVM or V8 isolate).
- Spec-driven development (Codeplain): review and maintain specs, treat generated code as disposable, and regenerate it with cheaper models when dependencies change.
- Cursor shut down Continue after acquiring it; the Apache 2.0 code stays public for forks, and users had a July 15 export deadline.
- LLM pipelines fail probabilistically, so green dashboards can hide bad output; tracing each step asynchronously is the suggested fix.

## Links

### TNS essential reads

- [AWS, Microsoft, and Google agree the session is the new unit of compute](https://thenewstack.io/agent-session-aware-runtime/) — Compares session isolation across AWS AgentCore (per-session Firecracker microVMs), Microsoft Foundry (per-session VM sandboxes with dedicated agent identities), Google (sandbox only for untrusted code, external state) and Anthropic (session log, stateless harness, sandbox).
- [After Fable 5 ban, Anthropic and 19 organizations launch open source security body](https://thenewstack.io/akrites-open-source-vulnerability-coordination/) — Akrites, hosted by the Linux Foundation with Anthropic, Google, OpenAI and Microsoft among founders, aims to coordinate fixes for open source vulnerabilities before they are exploited. (not read: fetch limit)
- [Codeplain makes the case for spec-driven development](https://thenewstack.io/codeplain-spec-driven-regenerative-code/) — Codeplain's Plain spec language and plain-forge agent framework have agents draft specs that humans review, then cheaper models generate the code; specs capture intent and often survive dependency breakage unchanged.
- [Cursor quietly acquires Continue](https://thenewstack.io/cursor-acquires-continue-coding/) — An apparent acqui-hire of the 34K-star open-source assistant: the product is shut, billing stopped, data export ended July 15, and the Apache 2.0 code remains forkable.
- [OpenClaw and Hermes agree on what an agent is; they disagree on what controls it](https://thenewstack.io/?p=22827654) — Contrasts two agent harnesses: OpenClaw bets on broad gateways to channels and tools, Hermes bets on memory, and platform vendors want both. (not read: fetch limit)
- [PagerDuty's CAIO says most AI incident tools are missing a critical layer](https://thenewstack.io/ai-incident-management-harness/) — Argues MCP access alone isn't enough for AI incident response; teams need an agent harness with memory of past incidents. (not read: fetch limit)
- [Your AI pipeline is broken, and your dashboards don't know it](https://thenewstack.io/debugging-probabilistic-ai-systems/) — Treat LLM failures as probabilistic rather than logic bugs, and monitor them with asynchronous tracing of each pipeline step. (not read: fetch limit)
- [What permissionless ownership really asks of you](https://thenewstack.io/permissionless-ownership-raising-hand/) — Career piece on turning "someone should fix this" into acting yourself, and what that costs and demands. (not read: fetch limit)

### From Towards Data Science

- [How to create powerful loops in Claude Code](https://towardsdatascience.com/how-to-create-powerful-loops-in-claude-code/) — Guide to goal-driven, self-verifying agent loops that run until a task is complete, letting several agents work in parallel, plus a two-step verification method to catch bugs early. (not read: fetch limit)

## Packages and tools

- [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.md) — Managed agent runtime that gives each session a dedicated Firecracker microVM. · area: ai-llm
- [Firecracker](https://github.com/firecracker-microvm/firecracker) — Lightweight microVM monitor used for per-session isolation. · area: devops-infra
- [Continue](https://github.com/continuedev/continue) — Open-source AI coding assistant; product shut down after Cursor's acquisition, code still Apache 2.0. · area: ai-llm
- [OpenClaw](https://docs.openclaw.ai/) — Open agent harness built around broad gateways to channels and tools. · area: ai-llm
- [OpenSearch](https://github.com/opensearch-project/OpenSearch) — Open-source search and analytics engine, pitched for both observability and agent evaluation. · area: observability

## Worth learning next

- Compare microVM (Firecracker) and V8 isolate sandboxing for running agent-generated code from a Node.js service.
- Try a spec-first workflow on a small backend module and see how well regenerated code holds up across dependency upgrades.

## Source

- Issue on the web: https://info.thenewstack.io/tns-weekly-update-527
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f2d36d4b5d56a0)
