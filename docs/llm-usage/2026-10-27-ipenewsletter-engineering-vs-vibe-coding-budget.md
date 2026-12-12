---
title: "Engineering vs. Vibe-Coding: Where to Spend Your Budget"
source: "Last Week in Plain English"
date: 2026-10-27
topic: llm-usage
tags: [coding-agents, tooling, developer-experience, nodejs, security-releases]
link: "https://ipenewsletter.substack.com/p/engineering-vs-vibe-coding-where-to-spend-your-budget"
gmail_thread: "1a17cb3d28f3264c"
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

## Links

### From the workshop

- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) — Anthropic's guide to building reliable LLM agents with simple, composable patterns, separating fixed workflows from model-directed agents and walking through prompt chaining, routing, parallelisation, orchestrator-workers and evaluator-optimizer.
- [Momentum as an AI moat (a16z)](https://a16z.com/momentum-as-ai-moat/) — An a16z partner argues that consumer AI has no lasting moat yet because models change so fast, so launch speed, traction and distribution matter most, with examples of tactics such as hackathons and building in public.

### The agent-ready checklist

- [The CLI Spec](https://cli-agent-spec.github.io/) — A specification for command-line tools that agents can call reliably, listing dozens of failure modes such as hanging prompts and unsafe retries, with requirements, JSON schemas and a conformance kit to prevent them.
- [Agent-Native CLI principles](https://agentfirstcli.github.io/) — A set of 16 principles for CLIs that work for both people and agents, covering structured output, semantic exit codes, non-interactive behaviour, idempotent operations, machine-readable help and safety.
- [Command Line Interface Guidelines](https://clig.dev/) — An open guide to designing command-line programs for humans first while still composing well with other tools, with practical advice on help text, output, flags, interactivity, configuration and errors.
- [Don't rewrite your CLI for agents (Microsoft)](https://developer.microsoft.com/blog/dont-rewrite-your-cli-for-agents/) — A Microsoft developer blog experiment finding that agents were more accurate and much cheaper using a CLI's normal flags than a single JSON payload, so it advises keeping argument-based CLIs and offering JSON only as an extra.
- [RFC 8628: OAuth 2.0 Device Authorization Grant](https://www.rfc-editor.org/rfc/rfc8628) — The IETF standard for the OAuth 2.0 device flow, where a device with no usable browser shows a short code and URL, the user approves on another device such as a phone, and the device polls until sign-in completes.

### Bits and bytes

- [PHP security releases, 21 October 2026](https://www.php.net/archive/2026.php#2026-10-21-5) — PHP's notice of the releases that fix the two PHP2Shell remote code execution bugs and its advice that updating is the only full fix.
- [The internet goes on high alert after discovery of 8 compromised TLS certs](https://arstechnica.com/security/2026/10/the-internet-goes-on-high-alert-after-discovery-of-8-compromised-tls-certs/) — Ars Technica on eMudhra revoking eight intermediate CA certificates whose private keys were tiny numbers. (not read: failed)
- [eMudhra exits global digital certificates business](https://www.reuters.com/legal/litigation/indian-firm-emudhra-exits-global-digital-certificates-business-after-2026-10-22/) — Reuters on the certificate authority leaving the business after the incident. (not read: failed)
- [Node.js October 2026 security releases](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases) — The Node.js project's notice of security releases for the 22.x, 24.x and 26.x lines, fixing high-severity issues including a TLS hostname check bypass and a Brotli decoder memory bug, plus dependency updates, and listing the versions to upgrade to.
- [Anthropic donates Agent Skills to the Agentic AI Foundation](https://mixed-news.com/en/anthropic-agent-skills-agentic-ai-foundation/) — Report on Anthropic handing the SKILL.md standard for packaging agent knowledge and workflows to the Linux Foundation's agentic AI group. (not read: failed)
- [DeepSeek opens its in-house search engine to developers](https://www.searchenginejournal.com/deepseek-opens-its-in-house-search-engine-to-developers/) — Search Engine Journal on DeepSeek's new Search API and its unexplained claim to filter "GEO manipulation". (not read: failed)
- [Major US banks are locking out AI agents that log in with customer credentials](https://the-decoder.com/major-us-banks-are-locking-out-ai-agents-that-log-in-with-customer-credentials/) — Report on large banks blocking or limiting third-party agents after finding them inside customer accounts. (not read: failed)
- [TorchTPU: running PyTorch natively on TPUs](https://developers.googleblog.com/en/torchtpu-running-pytorch-natively-on-tpus-at-google-scale/) — Google's announcement of an open-source PyTorch backend for TPUs, with custom kernels, a compile cache, torch.compile support and distributed training. (not read: failed)

## Packages and tools

- [nodemailer](https://www.npmjs.com/package/nodemailer) — Node.js email client library; it can keep working with a managed relay's SMTP credentials instead of being replaced · area: http-networking
- [Amazon SES](https://aws.amazon.com/ses/) — AWS's email sending service, one of the models' top three picks · area: http-networking
- [Resend](https://www.npmjs.com/package/resend) — Transactional email API client, one of the models' top three picks · area: http-networking
- [Postmark](https://www.npmjs.com/package/postmark) — Transactional email API client, one of the models' top three picks · area: http-networking
- [Puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation for Node.js; a featured post found a separate browser context per tab sped up concurrent work about 3.3x · area: testing
- [Lovable](https://lovable.dev) — AI app builder that runs agents in cloud sandboxes · area: ai-llm
- [Bolt](https://bolt.new) — AI app builder in the browser · area: ai-llm
- [Base44](https://base44.com) — AI app builder named among the tools that took over the prompt-to-app market · area: ai-llm
- [Replit](https://replit.com) — Cloud IDE with an AI app-building agent · area: ai-llm
- [Claude Code](https://code.claude.com) — Anthropic's coding agent, whose background terminals cannot answer interactive prompts · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor, also unable to answer interactive prompts in background terminals · area: ai-llm
- [Vercel](https://vercel.com) — Serverless hosting platform where outbound SMTP is awkward, so HTTP email APIs fit better · area: devops-infra
- [Cloudflare Workers](https://workers.cloudflare.com) — Edge runtime that favours stateless HTTP calls over SMTP connections · area: devops-infra
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless functions where persistent SMTP pools are a poor fit · area: devops-infra
- [PHP](https://www.php.net) — Patched two actively exploited remote code execution flaws; versions 8.1 and older get no fix · area: runtime
- [Node.js](https://nodejs.org) — Shipped patches for critical CVEs the same week · area: runtime
- [Agent Skills](https://github.com/anthropics/skills) — The SKILL.md format for giving agents packaged knowledge and workflows, now under the Linux Foundation · area: ai-llm
- [TorchTPU](https://developers.googleblog.com/en/torchtpu-running-pytorch-natively-on-tpus-at-google-scale/) — New open-source (Apache 2.0) PyTorch backend for Google TPUs · area: ai-llm

## Worth learning next

- Designing Node.js CLIs that are safe for agents: idempotent init, `--json`, non-interactive auth via device flow.
- Email delivery pipelines: SES with bounce/complaint SNS webhooks feeding a suppression list.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/engineering-vs-vibe-coding-where-to-spend-your-budget
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17cb3d28f3264c)
