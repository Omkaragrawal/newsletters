---
title: "Anthropic, OpenAI, the Pentagon, and you"
source: "The New Stack"
date: 2026-03-06
topic: ai-engineering
tags: [ai-news, ai-agents, agent-security, open-source, databases, digest]
link: ""
gmail_thread: "19cc37bed6db576d"
---

## Summary

Issue 510 of The New Stack's weekly roundup. The most-read story was the dispute between Anthropic, OpenAI and the US Defense Department over who controls frontier models and for what. Other picks: Red Hat's first full AI platform, the Commonhaus Foundation's approach to housing solo-maintainer open source projects, "intent engineering" for structuring agent goals, Cloudflare serving Markdown to AI agents, Karpathy moving past the term "vibe coding", how databases change when agents are the main users, and a podcast on NanoClaw, a minimal, container-isolated alternative to OpenClaw. Pages were not opened (fetch limit), so summaries are from the issue text.

## Key takeaways

- Agent frameworks are trending toward small codebases with strong isolation: NanoClaw runs each agent in its own container to limit blast radius and dependency bloat.
- Agents are becoming primary database users, which pushes for fast, ephemeral, isolated databases (spin up per task, throw away) rather than one long-lived shared instance.
- Structuring an agent's goals and constraints ("intent engineering") matters as much as the model choice.
- Cloudflare can now return Markdown instead of HTML to AI agents, cutting token usage for agents reading the web.
- Static credentials (passwords, API keys, long-lived tokens) in AI systems widen blast radius; short-lived, identity-based access is the safer default (point from a sponsor slot, so weigh it accordingly).

## Links

- [NanoClaw's answer to OpenClaw is minimal code, maximum isolation](https://thenewstack.io/nanoclaw-minimalist-ai-agents/) — TNS Agents episode with Gavriel Cohen on a minimalist agent framework built around container isolation (not read: fetch limit)
- [Commonhaus open source governance](https://thenewstack.io/commonhaus-open-source-governance/) — Interview with co-founder Erin Schnabel on a foundation that gives solo maintainers a home without heavy corporate strings (not read: fetch limit)
- Week's top story on OpenAI, Anthropic and the Pentagon — TNS coverage of the AI labs' fraught relationship with the Defense Department; the email only had a tracking link (not read: failed)
- [Red Hat introduces its first out-and-out AI platform](https://thenewstack.io/red-hat-introduces-its-first-out-and-out-ai-platform/) — Red Hat positioning itself as a full-stack AI platform vendor (not read: fetch limit)
- [Intent engineering for AI agents](https://thenewstack.io/intent-engineering-ai-agents/) — Why how you define an agent's goals matters as much as the underlying model (not read: fetch limit)
- [Python indexing vs for loops: what's really faster](https://thenewstack.io/python-indexing-vs-for-loops-whats-really-faster/) — Benchmarks showing the answer is more nuanced than "for loops are always faster" (not read: fetch limit)
- WebAssembly, Kubernetes-native AI and the ROI of open source contributions — Three further reader favourites; only tracking links in the email (not read: failed)
- [Cloudflare's Markdown for agents](https://thenewstack.io/cloudflares-markdown-for-agents-automatically-make-websites-more-aifriendly) — Cloudflare converting pages to Markdown for AI agents, framed as part of a more transparent web (not read: fetch limit)
- [From vibes to engineering: how AI agents outgrew their own terminology](https://thenewstack.io/from-vibes-to-engineering-how-ai-agents-outgrew-their-own-terminology/) — Karpathy wants to retire "vibe coding"; analysts say the practice itself changed fast (not read: fetch limit)
- What happens to a database when the user is an AI agent — Argues agents are the new primary database users, needing speed, elastic ephemerality and isolation; only a tracking link in the email (not read: failed)

## Packages and tools

- [NanoClaw](https://github.com/qwibitai/nanoclaw) — Minimal personal AI agent that runs each agent in an isolated container · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Popular open source personal AI agent that NanoClaw positions against · area: ai-llm
- [Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents) — Cloudflare feature that serves Markdown versions of pages to AI agents · area: http-networking
- [Teleport](https://goteleport.com/) — Identity-based infrastructure access platform (issue sponsor) · area: security

## Worth learning next

- Sandboxing agent tool execution with containers (Docker) and short-lived credentials.
- Database patterns for agent workloads: branching, ephemeral instances and per-tenant isolation.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc37bed6db576d)
