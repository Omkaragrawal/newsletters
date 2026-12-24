---
title: "Week in Review: Clarifying the Claude confusion"
source: "The New Stack"
date: 2026-02-27
topic: llm-usage
tags: [claude-code, agent-frameworks, kubernetes, vertical-pod-autoscaling, feature-flags, appsec]
link: ""
gmail_thread: "19c9f6bb858b4f59"
---

## Summary

The New Stack's weekly issue 509 is dominated by Anthropic: a Claude Code documentation clean-up made developers fear that using their Claude subscriptions with third-party clients like OpenClaw would get accounts banned, and Anthropic then clarified that nothing changed for the Agent SDK and Max plans. The issue also argues that the agent-framework race is a rerun of the container wars, highlights Kubernetes 1.35 in-place pod resizing with VPA, six patterns for agentic knowledge bases, Claude Sonnet 4.6, AI-driven vulnerability discovery, and a Makers podcast on feature flags as the safety net for AI agents.

## Key takeaways

- Bet on protocols, not frameworks: big vendors give agent frameworks away to own the orchestration layer, much as Docker and Kubernetes fought over containers, so open protocols are the safer long-term dependency against lock-in.
- Kubernetes 1.35 lets Vertical Pod Autoscaling resize CPU and memory of running pods in place, without eviction or restart, which removes a long-standing pain for databases and other stateful workloads.
- Anthropic's clarification: developers can still use their API keys to power community tools like OpenClaw and NanoClaw; the scare came from a docs change, not a policy change.
- Feature flags are being repositioned as the control point for AI-generated changes: ship agent output behind flags so it can be switched off instantly.
- AI agents (e.g. XBOW) find vulnerabilities at machine scale, so AppSec teams need triage and remediation that keep up with that volume.

## Links

### Week in review

- [Anthropic Agent SDK confusion](https://thenewstack.io/anthropic-agent-sdk-confusion/) — Report on the Claude Code docs change that sparked fears of bans for third-party clients, and Anthropic's statement that Agent SDK and Max usage is unchanged. (not read: fetch limit)
- [The reason big tech is giving away AI agent frameworks](https://thenewstack.io/agent-framework-container-wars/) — Argues the agent-framework shakeout mirrors the container wars, with LangChain, Microsoft and others racing to be the agent "OS", and recommends betting on protocols. (not read: fetch limit)

### Engineering highlights

- [Why Kubernetes 1.35 is a game-changer for stateful workload scaling](https://thenewstack.io/kubernetes-vpa-inplace-resize/) — How to use VPA with in-place pod resize in 1.35 to change resources of running pods without evictions. (not read: fetch limit)
- [6 agentic knowledge base patterns emerging in the wild](https://thenewstack.io/?p=22815298) — Six approaches organisations use to build knowledge bases for agents, from evolved RAG to graph-based memory. (not read: fetch limit)
- [Claude Sonnet 4.6 launch](https://thenewstack.io/claude-sonnet-46-launch/) — Anthropic's mid-tier model said to reach Opus-level coding and better computer use at Sonnet pricing (the email calls it "Claude 3.6 Sonnet"). (not read: fetch limit)

### Reader favourites

- [AI agents are accelerating vulnerability discovery. Here's how AppSec teams must adapt](https://thenewstack.io/?p=22815412) — GitLab's CISO on how agents like XBOW and Auspex change vulnerability discovery and how security teams should reorganise for machine-scale findings. (not read: fetch limit)

### Podcast

- [The developer as conductor: leading an orchestra of AI agents with the feature flag baton](https://thenewstack.io/feature-flags-ai-agents/) — Makers episode with Dynatrace and DevCycle after Dynatrace acquired DevCycle, on feature flags as the safety net for AI-era releases. (not read: fetch limit)

## Packages and tools

- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-typescript) — Anthropic's SDK for building agents on the Claude Code harness. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Community-built personal agent client that can run on Claude. · area: ai-llm
- [Vertical Pod Autoscaler](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler) — Kubernetes autoscaler for pod CPU and memory; with 1.35 it can resize running pods in place. · area: devops-infra
- [DevCycle](https://devcycle.com) — Feature flag platform, now part of Dynatrace. · area: devops-infra
- [XBOW](https://xbow.com) — Autonomous AI penetration-testing agent. · area: security

## Worth learning next

- Trying in-place pod resize on a stateful service (Kafka broker or Postgres) in a test cluster and noting which resources can change without restart.
- Wrapping AI-generated backend changes behind feature flags with a kill switch and metrics.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9f6bb858b4f59)
