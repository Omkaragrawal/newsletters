---
title: "setup your 24/7 ai assistant"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-01-26
topic: llm-usage
tags: [personal-agents, agent-security, sandboxing, token-costs, telegram]
link: "https://www.stayingahead.com/p/setup-your-24-7-ai-assistant"
gmail_thread: "19bfa29b1a3e9065"
---

## Summary

A hands-on setup guide for Clawdbot (later renamed OpenClaw), the self-hosted AI agent that went viral in January 2026 with 18,000+ GitHub stars in three weeks. It explains the model (a Gateway process that receives messages from WhatsApp, Telegram or Discord, calls the model API and replies), then gives two install paths: a 10-minute local test and a roughly 30-minute always-on setup on a small Hetzner VPS reached privately over Tailscale. It closes with channel pairing, limits (flaky browser automation, high token bills, rough onboarding), security hardening and debugging commands, plus three AI dev tools of the week. A marketing newsletter ad at the end is left out.

## Key takeaways

- What sets it apart from a chatbot: persistent memory across conversations, proactive messages, and full computer access (shell, browser automation, files), so treat it as a remote shell driven by an LLM.
- Harden it before use: require pairing so unknown senders must be approved, keep the Gateway bound to 127.0.0.1 and reach it through an SSH tunnel or Tailscale Serve instead of a public port, set spending limits in the model provider's dashboard, and sandbox non-main sessions (group chats) in Docker containers.
- Costs climb fast: one heavy user burned 180 million tokens in a week, and three agents cost about $300 a month in API fees; route routine work to cheap models and save the top model for hard tasks.
- Hosting numbers: a $3.90 Hetzner CAX11 (2 ARM vCPU, 4 GB RAM) handles chat; 1 GB machines hit out-of-memory during npm install, so use 2 GB or add swap; give it more RAM if you want browser automation.
- Prefer Telegram (official bot API via BotFather) over WhatsApp, which has no bot concept and may flag a personal number; use a dedicated number if you do use WhatsApp.
- `clawdbot doctor` finds misconfiguration and `clawdbot status --all` prints a debug report to paste; Windows needs WSL2.

## Links

- [Clawdbot docs (now OpenClaw docs)](https://docs.openclaw.ai/) — Install, configuration and operations docs for the self-hosted gateway that connects chat apps to AI agents, covering models, tools, plugins, automation, security and troubleshooting.
- [Poke as your EA](https://www.stayingahead.com/p/this-ai-can-be-your-ea) — An earlier Staying Ahead post about Poke, a messaging-based AI assistant; the link now shows only a community sign-up page.

## Packages and tools

- [Clawdbot / OpenClaw](https://docs.openclaw.ai/) — Self-hosted personal AI agent that lives in WhatsApp, Telegram or Discord, with memory, proactive messages and shell and browser access. · area: ai-llm
- [Tailscale](https://tailscale.com/) — WireGuard-based private mesh network; used to reach the agent's Gateway on a VPS without opening public ports. · area: devops-infra
- [Blinky](https://github.com/seahyinghang8/blinky) — Open-source VS Code agent that debugs backend bugs with LLMs, the Language Server Protocol and print-statement debugging. · area: ai-llm
- [CodeSquire](https://codesquire.ai/) — Chrome-extension AI assistant for data scientists in Colab, BigQuery and JupyterLab; turns comments into code and plain English into SQL. · area: ai-llm
- [Code to Flow](https://codetoflow.com/) — Turns code into flowcharts, sequence or class diagrams and exports SVG, PNG or PDF. · area: utilities

## Worth learning next

- Read how the agent's sandbox mode runs sessions in Docker and compare it with running any LLM tool-executing service in a locked-down container.
- Set up Tailscale Serve or an SSH tunnel for an internal admin endpoint on a home server instead of exposing it publicly.

## Source

- Issue on the web: https://www.stayingahead.com/p/setup-your-24-7-ai-assistant
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bfa29b1a3e9065)
