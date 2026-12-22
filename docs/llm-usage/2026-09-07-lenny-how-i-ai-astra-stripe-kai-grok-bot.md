---
title: "How I AI: GPT-6 Astra is a banger + Stripe's AI playbook + Grok Bot vs. OpenClaw"
source: "Lenny's Newsletter (How I AI)"
date: 2026-09-07
topic: llm-usage
tags: [ai-adoption, agent-design, agent-skills, ai-governance, computer-use]
link: "https://www.lennysnewsletter.com/p/how-i-ai-gpt-6-astra-is-a-banger"
gmail_thread: "1a07c6fa5dfcddb5"
---

## Summary

The weekly roundup of three How I AI episodes. Stripe's Sharadh Krishnamurthy explains how a 1.5-person team built Kai, an internal agent now used weekly by over 10,000 employees, and why scaling it was a governance and infrastructure problem. Claire Vo describes replacing her OpenClaw agent stack with Grok Bot (bots as "new hires", approval gates, a structured migration), and tests GPT-6 Astra on computer use, browser QA, hardware reverse-engineering and 3D work.

## Key takeaways

- Agents amplify existing weaknesses: at Stripe they nearly overwhelmed production, and the fix was infrastructure (agent-specific identities, priority signals, load shedding, a query layer that absorbs agent demand), not better prompts.
- Strong data and developer infrastructure (a tiered analytics catalog, a resilient Trino query engine, a trusted metrics layer) matters more than model choice; Stripe's advice is to grow DX and data teams before investing heavily in agents.
- "Projects" in Kai are configuration layers: a few experts set the default model, approved tools and which actions need human review for a whole team (for example, HR runs on a separate secure backend).
- Skill libraries need lifecycle management: Stripe has about 2,000 skills (about 50 used daily), and telemetry decides what to promote, merge or retire, because irrelevant skills pollute retrieval.
- Give each agent a name, job and scope like a new hire; let agents act alone on low-risk work and put an approval gate (for example, a button that opens the real Stripe refund) in front of consequential actions.
- Make agent proactivity explicit with scheduled routines so every recurring action is visible and auditable.
- Before switching agent platforms, export each agent's identity, schedules and config (without secrets) so the move is reversible.
- Computer-use agents are now precise enough for long browser QA sessions (race conditions, streaming edge cases), but at $10/$50 per million input/output tokens, reserve the expensive model for tasks worth it.

## Links

### Grok Bot vs. OpenClaw

- [Grok Bot Agent Templates and Workflows](https://www.chatprd.ai/how-i-ai/grok-bot-agent-templates-and-workflows) — Episode write-up with the agent templates Claire uses (not read: from issue text).
- [How to Build a Personal AI Stylist to Curate Your Wardrobe](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-personal-ai-stylist-to-curate-your-wardrobe) — Workflow for a shopping and wardrobe agent (not read: from issue text).
- [How to Create an AI-Powered Family Newspaper and Logistics Coordinator](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-an-ai-powered-family-newspaper-and-logistics-coordinator) — A home agent that prints a daily family digest instead of adding screen time (not read: from issue text).
- [How to Automate Customer Support with a 5-Star AI Agent](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-customer-support-with-a-5-star-ai-agent) — Support agent that handles refunds behind a human approval button (not read: from issue text).

### Stripe's enterprise AI playbook

- [How Stripe Built Kai: Data Dashboards, Reusable Skills, and Enterprise AI Governance](https://www.chatprd.ai/how-i-ai/how-stripe-built-kai-data-dashboards-reusable-skills-and-enterprise-ai-governance) — Write-up of the Kai episode: projects, tool policies, skills and governance (not read: from issue text).
- [How to Create a Custom Data Dashboard on the Fly with a Natural Language AI Agent](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-a-custom-data-dashboard-on-the-fly-with-a-natural-language-ai-agent) — Building dashboards by asking the agent in plain language over the metrics layer (not read: from issue text).
- [How to Turn a One-Off AI Chat Session into a Reusable Workflow for Your Team](https://www.chatprd.ai/how-i-ai/workflows/how-to-turn-a-one-off-ai-chat-session-into-a-reusable-workflow-for-your-team) — Converting a successful session into a tested, reusable skill (not read: from issue text).
- [How to Implement AI Governance with Context-Aware Project Controls](https://www.chatprd.ai/how-i-ai/workflows/how-to-implement-ai-governance-with-context-aware-project-controls) — Per-team project settings for models, tools and review rules (not read: from issue text).

### GPT-6 Astra review

- [GPT-6 Astra Review: Hardware, 3D Games, and Coding](https://www.chatprd.ai/how-i-ai/gpt-6-astra-review-hardware-3d-games-and-coding) — Write-up of the Astra tests (not read: from issue text).
- [How to Automate YouTube Thumbnail Creation from Flora to Figma with AI](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-youtube-thumbnail-creation-from-flora-to-figma-with-ai) — Agent producing on-brand thumbnails inside existing design tools (not read: from issue text).
- [How to Automate Complex Lead Routing in a CRM with GPT-6 Astra](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-complex-lead-routing-in-a-crm-with-gpt-6-astra) — Computer use editing a node-based workflow builder (not read: from issue text).
- [How to Hack and Control a Bluetooth Speaker Using GPT-6 Astra](https://www.chatprd.ai/how-i-ai/workflows/how-to-hack-and-control-a-bluetooth-speaker-using-gpt-6-astra) — Reverse-engineering a device with no public API and building a CLI for it (not read: from issue text).

## Packages and tools

- [Trino](https://trino.io) — Distributed SQL query engine behind Stripe's analytics, now queried by agents too · area: databases-orms
- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted personal agent platform Claire migrated away from · area: ai-llm
- [Tailscale](https://tailscale.com) — Mesh VPN she used to reach a Mac Mini agent host over SSH · area: devops-infra
- [Blender](https://www.blender.org) — 3D tool Astra used to build a game from one prompt · area: utilities

## Worth learning next

- Rate limiting, load shedding and separate service identities for agent traffic hitting internal APIs.
- Designing human-approval gates for risky agent actions (refunds, payments, deletes).

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-gpt-6-astra-is-a-banger
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07c6fa5dfcddb5)
