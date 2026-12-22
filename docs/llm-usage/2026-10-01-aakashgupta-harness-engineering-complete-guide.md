---
title: "Harness Engineering: Your Complete Guide"
source: "Product Growth (Aakash Gupta)"
date: 2026-10-01
topic: llm-usage
tags: [agent-harness, context-engineering, claude-code, mcp, ai-agents]
link: "https://www.news.aakashg.com/p/harness-engineering"
gmail_thread: "1a0f5ee7603c8cdc"
---

## Summary

A product-manager-level guide to harness engineering, framed as the superset of prompt and context engineering: an agent is the model plus everything around it. It lists eight parts of a harness, four kinds of harness (personal, team, company and per-feature) and starts a worked example of growing a personal harness step by step. Free preview only: the rest of the ladder, the case studies and the "Harness Spec" template are for paid subscribers.

## Key takeaways

- Agent = model + harness; the harness is what lets a model act, remember and stop, so a decent model in a strong harness tends to beat a strong model in a weak one.
- The eight harness parts: instructions (CLAUDE.md / AGENTS.md), context, skills loaded on demand, memory, permissions, tools (files, terminal, MCP), checks including evals, and the plan-act-observe loop with an effort setting.
- Ashby's law of requisite variety applies: the harness has to cover as many situations as the agent can get into, which is why a per-feature harness serving all customers is the hardest kind.
- In the worked example, plain chat called a launch "solid", while the same prompt with product analytics connected over MCP found a 6.8% opt-out rate in enterprise accounts; tools change the answer, not just the polish.
- Permissions are the layer that should stop destructive actions; the post cites a case where an agent wiped a developer's machine and argues the harness, not only the model, was at fault.

## Worth learning next

- Writing a CLAUDE.md / AGENTS.md and permission rules for a Node.js backend repo
- Building evals as harness "checks" for an agent feature

## Source

- Issue on the web: https://www.news.aakashg.com/p/harness-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f5ee7603c8cdc)
