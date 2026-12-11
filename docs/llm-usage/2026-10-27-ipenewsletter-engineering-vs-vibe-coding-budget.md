---
title: "Engineering vs. Vibe-Coding: Where to Spend Your Budget"
source: "Last Week in Plain English"
date: 2026-10-27
topic: llm-usage
tags: [coding-agents, tooling, developer-experience, nodejs, security-releases]
link: "https://ipenewsletter.substack.com/p/engineering-vs-vibe-coding-where-to-spend-your-budget"
---

## Summary

An indie team's notes on deciding how much engineering rigour each piece of code deserves now that AI makes prototypes cheap. Low-stakes internal automations get hard caps but little else, customer-facing paths get idempotency and deterministic state; the moat shifts from building to distribution. The most reusable part is an "agent-ready" checklist for CLIs and dev tools that coding agents will drive, plus an audit of how six LLMs answer "should I replace Nodemailer/SMTP with a transactional email API?" and a short security news roundup.

## Key takeaways

- Tier your rigour: even throwaway internal agents need hard `max_steps`, timeouts and token budgets in code; customer-facing pipelines need idempotency keys and deterministic state gates. A runaway internal loop that sends eight emails was "fixed" with two prompt lines because the cost was zero.
- Agent-ready CLI checklist: support `--yes` to skip interactive prompts, but fail loudly (don't auto-confirm) on destructive commands without it; add `--json` output with no ASCII art; support headless auth (OAuth device flow or an env-var API key, never a raw `--api-key` flag that leaks into logs); make `init`/setup idempotent so re-running it doesn't duplicate config or wipe `.env`.
- Nodemailer is a client library, not a mail server: you can keep it and point SMTP at a managed relay like SES. The real reason to move to an HTTP email API is serverless/edge runtimes that block outbound SMTP and dislike multi-round-trip TCP.
- A 200 from an email API means "queued", not "delivered": you still need bounce and complaint webhooks.
- Concurrent Puppeteer on Node: giving each tab its own browser context raised throughput ~3.3x at 50 tabs (suspected shared HTTP-cache contention).
- Same-week emergency patches: PHP RCEs (PHP2Shell, no fixes for 8.1 and older), Node.js critical CVEs, and an Indian CA revoking intermediates whose private keys were tiny integers.

## Worth learning next

- Designing Node.js CLIs that are safe for agents: idempotent init, `--json`, non-interactive auth via device flow.
- Email delivery pipelines: SES with bounce/complaint SNS webhooks feeding a suppression list.
