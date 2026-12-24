---
title: "What is OpenClaw?"
source: "AI Supremacy (Michael Spencer)"
date: 2026-02-02
topic: ai-engineering
tags: [personal-agents, agent-security, open-weight-models, ai-news]
link: "https://www.ai-supremacy.com/p/what-is-openclaw-moltbot-2026"
gmail_thread: "19c1e248372955da"
---

## Summary

A sceptical opinion piece on OpenClaw (formerly Clawdbot, then Moltbot), the open-source personal assistant by Peter Steinberger that passed about 147k GitHub stars by early February 2026. The author explains what it is (an agent platform running on your machine, driven from chat apps like WhatsApp, Telegram, Discord and Slack, with persistent memory), questions whether its viral rise was organic, and stresses the security risk of an agent with OS-level access to your machine and private messages. The second half lists the wave of Chinese open-weight model releases in January 2026 and argues OpenClaw could become an on-ramp for those models.

## Key takeaways

- OpenClaw runs directly on your OS and apps, so an exposed or careless install is a security problem: researchers found public instances leaking credentials, and a maintainer warned that anyone who can't use a command line shouldn't run it.
- Its draw is persistent memory across weeks plus control from existing chat apps; the software is free and users pay only for model usage.
- Cloudflare released Moltworker, open-source middleware to run OpenClaw on its infrastructure instead of a local Mac mini.
- January 2026 open-weight releases were dominated by Chinese labs: Kimi K2.5, Qwen3-Max-Thinking, Qwen3-ASR and Qwen3-TTS, GLM-4.7, DeepSeek-OCR 2, DeepSeek's mHC (manifold-constrained hyper-connections) paper, and a DeepPlanning benchmark for long-horizon agent planning.
- The author's view (an opinion, not evidence): agents added little real economic value in 2025, and OpenClaw's hype benefits Chinese model providers most.

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI assistant that runs on your machine and is controlled from chat apps; formerly Clawdbot and Moltbot. · area: ai-llm
- [Moltworker](https://github.com/cloudflare/moltworker) — Cloudflare's open-source middleware for running OpenClaw on Cloudflare instead of local hardware. · area: ai-llm

## Worth learning next

- Threat-modelling a local agent with shell and messaging access: network exposure, secrets, prompt injection from incoming messages.
- Evaluating open-weight models (Kimi, Qwen, GLM, DeepSeek) for self-hosted agent backends.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/what-is-openclaw-moltbot-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c1e248372955da)
