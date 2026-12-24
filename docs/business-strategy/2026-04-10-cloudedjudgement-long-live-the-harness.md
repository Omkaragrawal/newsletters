---
title: "Clouded Judgement 4.10.26 - Long Live the Harness (Wrapper?) !"
source: "Clouded Judgement (Jamin Ball)"
date: 2026-04-10
topic: business-strategy
tags: [agent-harness, ai-agents, saas, valuations, build-vs-buy]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-41026-long-live"
gmail_thread: "19d778588548783b"
---

## Summary

Jamin Ball argues that the old "GPT wrapper" jibe had it backwards: the harness, the code that decides what a model sees, stores and retrieves at each step, carries a large share of real-world performance. He leans on Stanford's Meta-Harness paper, where swapping only the harness around a fixed model produced a 6x gap on the same benchmark, and on Anthropic's launch of Claude Managed Agents, which productises the generic harness layer. His advice to founders: buy the plumbing (sandboxing, auth, sessions), build the domain-specific orchestration. The usual SaaS valuation tables follow.

## Key takeaways

- Same model, same weights, different harness: up to a 6x performance gap on one benchmark; Meta-Harness's automatic search beat hand-built harnesses by 7.7 points on text classification while using 4x fewer tokens, and its maths harnesses transferred to five unseen models.
- Raw execution traces beat summaries as feedback for the harness optimiser by about 15 points at median, a measured cost of compressing context to save tokens.
- The optimiser itself used Claude Code to write harnesses: agents improving agents in a practical setting.
- Claude Managed Agents prices at standard token rates plus $0.08 per active session-hour, moving toward compute-runtime pricing; it also raises lock-in to one model vendor.
- Build vs buy: buy commodity infrastructure (sandbox, auth, session management, error recovery), build the domain-specific context and retrieval logic, because "fine" generic harnesses lose to tuned ones in competitive verticals.
- Likely path for winning AI apps: killer harness first, then the data it collects, then a post-trained and eventually pre-trained model of their own.
- Market snapshot: overall median EV/NTM revenue 3.0x, top-5 median 16.2x, high-growth median 9.9x; median net retention 109%, CAC payback 33 months, FCF margin 21%.

## Links

- [Meta-Harness: End-to-End Optimization of Model Harnesses (arXiv)](https://arxiv.org/abs/2603.28052) — The Stanford paper behind the 6x harness gap, the 15-point raw-trace result and harness transfer across models. (not read: fetch limit)
- [Claude Managed Agents (Claude blog)](https://claude.com/blog/claude-managed-agents) — Anthropic's launch post for hosted agent infrastructure (sandboxed execution, context management, error recovery, permissions, long-running sessions), naming Notion, Rakuten, Asana and Sentry as early users. (not read: fetch limit)

## Worth exploring next

- Context engineering for agents: what to retrieve, when, and when not to summarise traces.
- Which parts of an agent stack to own vs rent, using a Node.js agent service as the example.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-41026-long-live
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d778588548783b)
