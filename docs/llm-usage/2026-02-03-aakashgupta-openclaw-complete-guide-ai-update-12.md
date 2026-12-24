---
title: "Openclaw fka Moltbot fka ClawdBot - Your Complete Guide: AI Update #12"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-03
topic: llm-usage
tags: [personal-agents, agent-security, prompt-injection, open-weight-models, ai-news]
link: "https://www.news.aakashg.com/p/openclaw-guide"
gmail_thread: "19c20da61ba276c1"
---

## Summary

A weekly AI update whose deep dive is a practical guide to OpenClaw: what its three parts are, how to install it, five product-manager workflows built with single prompts, and a frank section on security risks. The news part leads with Moonshot's Kimi K2.5 open model and covers Chrome's agentic Auto Browse, OpenAI's Prism, Claude for Excel, Cloudflare's Moltworker, Google's Project Genie, and large funding rounds. It also covers Moltbook, a Reddit-style network where only AI agents post.

## Key takeaways

- OpenClaw has three parts: a gateway to chat apps (Telegram, WhatsApp, Slack, Discord, iMessage), a local agent that runs shell commands, scripts, browsers and files, and an LLM backend (Claude, GPT or Gemini). Settings, memory and instructions are plain folders and Markdown files on disk.
- Security is the real cost: in its first viral week researchers found 900+ instances exposed on Shodan with no auth, leaking API keys, OAuth tokens and chat histories, and one prompt-injection email made an instance forward the user's last five emails to an attacker.
- Safer setup: dedicated hardware or a VPS, never expose the gateway port publicly (use Tailscale), treat the gateway token like a password, enable Docker sandboxing (`sandbox.mode: "non-main"`) for group chats, and start with low-risk integrations.
- Example workflows (feedback aggregation across Zendesk, App Store, G2, X and Slack; email negotiation within limits; competitor watch on a cron; meeting prep 30 minutes before calls; contract-date monitoring) all come down to API tokens in environment variables plus one prompt.
- Kimi K2.5 is a mixture-of-experts model (32B active parameters, 384 experts, 8 routed plus 1 shared per token) with an Agent Swarm mode of up to 100 sub-agents, 76.8% on SWE-bench Verified, at $0.60 per million input and $3 per million output tokens.
- Agents swapping "skills" with each other (as on Moltbook) opens a supply-chain attack path for agents with elevated permissions.

## Links

- [OpenClaw official site](https://openclaw.ai) — Project home with install instructions; the quick start is a one-line install script followed by a setup wizard for model provider and chat channel. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Local autonomous agent framework with persistent memory and chat-app control; local UI on port 18789 after setup. · area: ai-llm
- [Moltworker](https://github.com/cloudflare/moltworker) — Cloudflare middleware to run OpenClaw on its Sandbox SDK for about $5/month instead of local hardware. · area: ai-llm
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli) — Moonshot AI's terminal coding agent, one way to use Kimi K2.5. · area: ai-llm
- [Tailscale](https://tailscale.com) — Private mesh networking, recommended for reaching an OpenClaw gateway without exposing ports. · area: devops-infra

## Worth learning next

- Prompt-injection defences for agents that read email or chat: separating instructions from data and requiring approval for outbound actions.
- Mixture-of-experts routing and why active-parameter count drives inference cost.

## Source

- Issue on the web: https://www.news.aakashg.com/p/openclaw-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c20da61ba276c1)
