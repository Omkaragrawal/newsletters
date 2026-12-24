---
title: "How I AI: GPT-5.6 review, How a solo builder runs 24/7 local AI, and What an agent harness is and how to build one"
source: "Lenny's Newsletter (How I AI)"
date: 2026-07-13
topic: llm-usage
tags: [agent-harness, local-llms, claude-agent-sdk, model-selection, coding-agents, bug-triage]
link: "https://www.lennysnewsletter.com/p/how-i-ai-gpt-56-review-how-a-solo"
gmail_thread: "19f5c08407920c6e"
---

## Summary

Weekly digest of three How I AI episodes hosted by Claire Vo. In the first she explains that a harness is just code around an agent and shows a small Claude Agent SDK harness she built to triage Sentry bugs at ChatPRD, with permissions as flags, a narrow Sentry adapter and a fixed artifact bundle per run. In the second, Alex Finn shows a 24/7 local AI fleet (Mac Studios, a DGX Spark, an RTX 5090) tied together with Tailscale, where cheap local models do volume work and Claude Code does the judgment step. In the third she benchmarks GPT-5.6 Sol against Claude Fable, Sonnet 5 and the other GPT-5.6 tiers on product work and makes Sol her daily driver.

## Key takeaways

- Build a custom harness when a job repeats with the same setup and outputs: encode constraints (for example "investigate only, don't write code") as a flag, give the agent a narrow tool adapter instead of broad MCP access, and emit the same artifacts each run (task log, issue brief, logs, report, HTML summary).
- Owning the harness lets you pick a model per step and set tool policies per invocation, which a single general-purpose coding tool can't; general agents are better used to orchestrate specialised harnesses than to do every job from an open prompt.
- Hybrid local plus frontier: a local model scans code for security issues every 20 minutes into a Markdown file and a frontier coding agent reviews that file once a day, which costs a fraction of running the frontier model on every scan.
- Match model to task: slow but strong local models for deep, latency-tolerant work, fast smaller ones for monitoring; "smartest model everywhere" wastes money.
- Run redundant agents (here several of two different agent frameworks) so the healthy ones can fix the broken ones after updates.
- Model choice is per task: Sol won on prototypes and collaborative writing, Terra on crisp PRDs, Sonnet 5 still sounded most natural for agentic voice; name aesthetic biases (Sol's heavy use of green) in prompts to steer around them.

## Links

### What a harness is and how to build one with Claude Agent SDK

- [How I Built a Custom AI Harness with the Claude Agent SDK for Bug Triage (ChatPRD)](https://www.chatprd.ai/how-i-ai/how-i-built-a-custom-ai-harness) — Write-up of the Sentry triage harness: workflow steps, encoded permissions, Sentry and Linear adapters, and the artifact bundle. (not read: fetch limit)

### This solo builder runs 24/7 local AI on his own hardware

- [Alex Finn's Local AI Fleet and Automated Software Factory (ChatPRD)](https://www.chatprd.ai/how-i-ai/alex-finns-local-ai-fleet-and-automated-software-factory) — Episode write-up covering the hardware tiers, model routing and build-review loops. (not read: fetch limit)
- [How to Assemble a Multi-Machine Local AI Fleet (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-assemble-a-multi-machine-local-ai-fleet) — Step-by-step workflow for networking several machines and assigning models to them. (not read: fetch limit)
- [How to Build an Automated Software Factory with AI Agents (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-an-automated-software-factory-with-ai-agents) — Morning planning prompt, build loop, review loop and emoji-triggered merge. (not read: fetch limit)
- [How to Set Up a Continuous Code Security Scan Using a Hybrid AI Workflow (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-set-up-a-continuous-code-security-scan-using-a-hybrid-ai-workflow) — Local model scans on a schedule, frontier model triages the findings daily. (not read: fetch limit)

### GPT-5.6 Sol vs. Claude Fable

- [My GPT-5.6 Sol Benchmark and 4 Game-Changing Workflows (ChatPRD)](https://www.chatprd.ai/how-i-ai/my-gpt-56-sol-benchmark-game-changing-workflows) — The five-part product-work benchmark and results across models. (not read: fetch limit)
- [How to Automate LinkedIn Messaging with AI Browser Control (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-linkedin-messaging-with-ai-browser-control) — Using Codex with browser control to triage and reply to messages. (not read: fetch limit)
- [How to Quickly Create Social Media Video Clips Using AI (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-quickly-create-social-media-video-clips-using-ai) — Cutting a talk recording into short clips with Codex and GPT-5.6. (not read: fetch limit)
- [How to Build a Gamified Homework App with AI in a Single Shot (ChatPRD)](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-gamified-homework-app-with-ai-in-a-single-shot) — One-prompt prototype example from the benchmark. (not read: fetch limit)

## Packages and tools

- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — Anthropic's SDK for building custom agent harnesses; used for the Sentry triage tool. · area: ai-llm
- [Sentry](https://sentry.io/) — Error monitoring service whose issues the harness investigates through a custom adapter. · area: observability
- [Tailscale](https://tailscale.com/) — Mesh VPN used to link the local AI machines so one agent can manage all of them. · area: devops-infra
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source personal agent, praised as the more reliable of the two agent frameworks across updates. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent run alongside Hermes for redundancy. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used with GPT-5.6 for browser control and video editing. · area: ai-llm

## Worth learning next

- Build a small Claude Agent SDK harness for one repeated backend task (for example triaging a CloudWatch alarm) with a read-only mode flag and a fixed report format.
- Local inference economics: when an always-on local model beats API pricing, and how to route cheap volume work locally and judgment calls to a frontier model.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-gpt-56-review-how-a-solo
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5c08407920c6e)
