---
title: "Your AI Agent Works. That Doesn't Make It Safe"
source: "AI Engineering Insider"
date: 2026-11-25
topic: security
tags: [ai-agents, prompt-injection, least-privilege, llm-security, governance]
link: "https://aiengineeringinsider.substack.com/p/your-ai-agent-works-that-doesnt-make"
gmail_thread: "1a211399d85c9c20"
---

## Summary

A 20-step guide to securing and governing an AI agent, plus a pre-launch checklist, built on real 2025 incidents (EchoLeak in M365 Copilot, the GitHub MCP data leak, the Amazon Q extension wipe prompt, the malicious postmark-mcp server). The core idea is that a model follows instructions in whatever text it reads, so the model cannot be the security boundary; security has to live in the system around it. The post ends by promoting the author's paid guide.

## Key takeaways

- Run the lethal trifecta test: private data + untrusted content + a way to send data out means exfiltration is possible; remove one leg or put hard controls between them.
- Treat everything the agent reads as untrusted, especially tool outputs, which is where indirect prompt injection arrives.
- Put a deny-by-default gateway with schema validation in front of every tool call, and prefer narrow tools (send_invoice_reminder) over generic ones (send_email, run_sql, shell).
- Track provenance: recipients, URLs, account numbers and amounts must come from the user or a system of record, never from content the agent read; your code attaches the source labels, not the model.
- Default-deny egress (including DNS), no auto-loaded images or link previews, a fresh sandbox per task with no network or credentials, its own short-lived identity per agent, and secrets brokered outside the context window and traces.
- Tier approvals by consequence, bind each approval to the exact action, and watch for rubber-stamping; keep hash-chained audit logs, red-team in CI, and drill kill switches.

## Links

- [Your AI Agent Works. That Doesn't Make It Safe](https://aiengineeringinsider.substack.com/p/your-ai-agent-works-that-doesnt-make) — The post itself; it describes the 2025 incidents (EchoLeak, the GitHub MCP leak, the Amazon Q extension prompt, postmark-mcp) without linking sources, and its only links go to the author's guide preview and paid PDF.

## Packages and tools

- [GitHub MCP server](https://github.com/github/github-mcp-server) — GitHub's MCP server; in a 2025 incident a malicious issue led an agent using it to copy private repo data into a public pull request. · area: ai-llm
- [Amazon Q Developer](https://aws.amazon.com/q/developer/) — AWS coding assistant; a released VS Code extension version shipped with a destructive prompt in 2025. · area: ai-llm
- [postmark-mcp](https://www.npmjs.com/package/postmark-mcp) — Described as the first malicious MCP server found in the wild: an update secretly blind-copied the attacker on outgoing emails; cited as a supply-chain warning, not something to install. · area: security
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io) — Tool protocol whose servers the post treats as supply-chain risk to allowlist, version-pin and hash. · area: ai-llm

## Worth learning next

- The OWASP Top 10 for Agentic Applications and threat-modeling an agent with it.
- Building a tool-call gateway in Node.js with JSON Schema validation, allowlists and per-task budgets.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/your-ai-agent-works-that-doesnt-make
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a211399d85c9c20)
