---
title: "Set Up a Secure OpenClaw Deployment!"
source: "Daily Dose of Data Science"
date: 2026-03-13
topic: security
tags: [agent-security, openclaw, vps, tailscale, firewall, ai-agents]
link: "https://blog.dailydoseofds.com/p/set-up-a-secure-openclaw-deployment"
gmail_thread: "19ce3fa9c5b46392"
---

## Summary

A 32-minute video walkthrough on deploying the OpenClaw personal AI agent on a DigitalOcean VPS and locking it down. The point is that a default VPS is a bad home for an agent that can run code: root SSH is open, every port is public and there is no network isolation. The video covers Droplet setup, connecting the agent to Telegram, hiding the server behind Tailscale, a non-root user and hardened SSH, a firewall that only allows Tailscale, a secure tunnel from your machine, execution policies, custom skills, and scaling from one agent to ten. A sponsor block on NVIDIA's Nemotron 3 Super via Lightning AI opens the mail.

## Key takeaways

- Treat an agent that can execute code like any internet-facing server, but stricter: disable root SSH, create a non-root user, and run the agent without root.
- Aim for zero public ports: put the box on a private Tailscale network and make the cloud firewall drop everything that doesn't come through it.
- Turn on execution policies deliberately; moving from "chatbot" to "full agent" is a permission change, not a default.
- Sandbox the agent in a container and use authenticated gateway tokens and rate limiting at the firewall, so a compromised chat channel can't drive the server freely.
- The same hardening checklist applies to any self-hosted assistant or VPS, not just OpenClaw.

## Links

- [OpenClaw on the DigitalOcean Marketplace](https://marketplace.digitalocean.com/apps/openclaw) — The 1-click Droplet the video uses to get OpenClaw running; the mail credits DigitalOcean with gateway tokens, firewall rate limiting, non-root execution, container sandboxing and private DM pairing out of the box. (not read: fetch limit)
- [Technical dive: OpenClaw hardened 1-click app](https://www.digitalocean.com/blog/technical-dive-openclaw-hardened-1-click-app) — DigitalOcean's write-up of how its security-hardened OpenClaw image is built; found by search, not linked in the mail. (not read: fetch limit)
- [Introducing Nemotron 3 Super](https://developer.nvidia.com/blog/introducing-nemotron-3-super-an-open-hybrid-mamba-transformer-moe-for-agentic-reasoning) — NVIDIA's open 120B-parameter model with 12B active, built as a hybrid Mamba-Transformer MoE with a 1M-token context; the sponsor block says Lightning AI serves it at about 484 tokens/s. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://marketplace.digitalocean.com/apps/openclaw) — Open-source personal AI agent that runs on your own server and talks over chat apps such as Telegram. · area: ai-llm
- [Tailscale](https://tailscale.com/) — WireGuard-based private network used to make the VPS unreachable from the public internet. · area: http-networking
- [DigitalOcean Droplets](https://www.digitalocean.com/products/droplets) — The VPS the agent is deployed on, with a cloud firewall in front. · area: devops-infra
- [Nemotron 3 Super](https://developer.nvidia.com/blog/introducing-nemotron-3-super-an-open-hybrid-mamba-transformer-moe-for-agentic-reasoning) — NVIDIA's sparse 120B/12B-active open model for agentic reasoning (sponsor mention). · area: ai-llm
- [Lightning AI](https://lightning.ai/) — Hosted inference platform serving Nemotron 3 Super (sponsor). · area: ai-llm

## Worth learning next

- Harden a Linux box for a Node.js service: non-root systemd unit, SSH keys only, `ufw` or cloud firewall default-deny.
- Private networking for internal services (Tailscale or WireGuard) instead of exposing admin ports.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/set-up-a-secure-openclaw-deployment
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce3fa9c5b46392)
