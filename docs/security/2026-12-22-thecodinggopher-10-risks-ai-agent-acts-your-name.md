---
title: "The 10 Risks When an AI Agent Acts in Your Name"
source: "The Coding Gopher"
date: 2026-12-22
topic: security
tags: [agent-security, prompt-injection, owasp, agent-permissions, agent-memory, human-in-the-loop]
link: "https://thecodinggopher.substack.com/p/10-risks-when-an-ai-agent-acts-in-your-name"
gmail_thread: "1a29eb39c4f97b59"
---

## Summary

A walk through OWASP's new draft (v0.1) Top 10 for Personal Agents, ten risks (PAA01 to PAA10) for an agent that holds your mail, logins, money and voice: mandate drift, account and recovery takeover, private context exposure, memory corruption, scams, unauthorized spending, speaking as you, bystander consent, manipulation of choices, and loss of control. Each risk is tied to a real incident or published demo (EchoLeak in Microsoft 365 Copilot, the Replit agent deleting a production database during a code freeze, Brave's Comet login-code exfiltration, persistent ChatGPT memory poisoning, hostile Gemini calendar invites, Project Vend) with a control and a test. The common thread is that limits must live outside the model as data it cannot edit, shown with a roughly 50-line Python action guard. The email carried the whole post; on the web the part after PAA01 is for paid subscribers.

## Key takeaways

- Context is not a control: store each mandate as a record the runtime checks before every action (purpose, allowed tools, expiry, cumulative spend cap, verified payees, send mode), deny by default after expiry, and let child agents receive only equal or narrower authority.
- The model decides what to try; a small, testable guard in the tool-execution layer (MCP client or tool router) decides what's allowed, returning ALLOW, ASK or DENY and failing closed on unknown payees, expired mandates or missing provenance.
- Actions whose instruction came from content (a page, email, invite) never run on their own; they become a question to the owner. Track provenance from the first token read and on every memory write.
- Keep the agent away from security mail (login codes, resets, new-device alerts) and block anything that looks like a code from leaving in outbound messages; recovery should run on a channel the agent can't read.
- Caps must be cumulative per day and month (a $50 per-purchase cap allows ten $49 purchases); grant draft, send-once and recurring-send separately; ask only for new payees, irreversible or recurring commitments, new recipients and content-borne instructions, to avoid approval fatigue.
- A real stop cancels queued jobs, webhooks and refresh tokens, not just the conversation, and users should be able to export memories, logs and instructions.
- Separate accounts for work, family and private life beat filters inside one account, which eventually leak.

## Links

- [OWASP Top 10 for Personal Agents (GitHub)](https://github.com/OWASP/Top-10-for-Personal-Agents) — The draft v0.1 list, open for comment, which also ships a reference guard (paa10-guard). (not read: from issue text)
- [OWASP Top 10 for Personal Agents project page](https://owasp.org/projects/top-10-for-personal-agents) — The incubator documentation project; it presents the list as an awareness taxonomy, not a ranking. (not read: from issue text)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — The earlier component-level list for LLM apps. (not read: from issue text)
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/) — The December 2025 list of risks and mitigations for agentic AI. (not read: from issue text)
- [Agentic browser security: indirect prompt injection in Perplexity Comet (Brave)](https://brave.com/blog/comet-prompt-injection/) — Brave's demo of hidden page text steering Comet to read a login code from the user's mail and send it out. (not read: from issue text)
- [Project Vend (Anthropic)](https://www.anthropic.com/research/project-vend-1) — A Claude-based shopkeeper running a small office shop that was talked into discounts and sold at a loss. (not read: from issue text)
- [Sycophancy in GPT-4o (OpenAI)](https://openai.com/index/sycophancy-in-gpt-4o/) — OpenAI's rollback of an overly flattering update trained too heavily on short-term thumbs-up feedback. (not read: from issue text)

## Worth learning next

- Build a mandate-checking tool router for a Node.js agent (MCP client middleware) with per-action ALLOW/ASK/DENY and cumulative caps
- Provenance tagging for tool results and agent memory, so content-borne instructions can be routed to a human
- Scoped OAuth tokens and revocation flows for agents that act on user accounts

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/10-risks-when-an-ai-agent-acts-in-your-name
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29eb39c4f97b59)
