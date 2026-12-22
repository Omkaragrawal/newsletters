---
title: "One-model loyalty is now dead."
source: "The New Stack"
date: 2026-10-10
topic: ai-engineering
tags: [model-routing, decision-models, llm-cost, weekly-digest]
link: ""
gmail_thread: "1a125e5c1b3ba24e"
---

## Summary

The New Stack Weekly Update #541. The lead: SpaceX's Grok Bot (built with Cursor) will route each task to the best backend model, including Claude Opus 5.5, MidJourney and Suno, and at least 10 of 22 company leaders TNS interviewed described the same habit of picking models per task and saving the expensive one for work that needs it. Essential reads cover a shared decision-model API (AWS, Upstage, Ollama), Claude building dashboards, OpenAI's public Decisions API beta, agent failures that pass CI and evals, and token optimisation as a systems problem. All links in the email are tracking redirects.

## Key takeaways

- When models converge on price, value moves to whoever decides which model gets each job; route by task and reserve frontier models for the tasks that need them.
- Decision models are converging on a common API (AWS, Upstage and Ollama agreed on one; OpenAI hasn't), giving cheaper, portable judgments, but shared code doesn't make the answers reliable.
- OpenAI's Decisions API is in public beta with image inputs; Perplexity, Cloudflare and Amazon push open-weight alternatives.
- An agent can return 200, pass a faithfulness check and still answer the wrong question; the evidence is in the trace, so trace-level review matters beyond pass/fail evals.
- Treat token optimisation as a distributed-systems and hardware-utilisation problem, not just prompt trimming.
- Quote of the week: don't use "open weight" and "open source" interchangeably.

## Links

### TNS essential reads

- AWS, Upstage and Ollama agree on a decision-model API. OpenAI hasn't signed on. — Decision models converging on a startup's API and what portability does and doesn't give you. (not read: from issue text)
- Claude can now build your dashboards — Anthropic's answer to OpenAI's data agent, showing the query behind each number. (not read: from issue text)
- Decision models are suddenly everywhere. OpenAI's is now public. — Decisions API public beta with image inputs and open-weight competitors. (not read: from issue text)
- It passed CI. It passed your evals. The customer still got the wrong answer. — Why traces, not status codes or single evals, explain agent mistakes. (not read: from issue text)
- The systems guide to production token optimization — Token efficiency as a distributed systems and hardware utilisation challenge. (not read: from issue text)
- Bit Cloud's next chapter starts after the AI builds your app (podcast) — Reusable, pre-reviewed components meeting AI app builders to cut the new code that needs review. (not read: from issue text)

## Packages and tools

- [Bit Cloud](https://bit.cloud/) — Component platform discussed in the podcast for reusing reviewed components with AI builders. · area: build-tooling
- [Ollama](https://ollama.com/) — Local model runner, one of the backers of the shared decision-model API. · area: ai-llm

## Worth learning next

- Building a model router in a Node.js backend (task classification, cost and latency budgets, fallbacks).
- Agent tracing (OpenTelemetry GenAI conventions) to debug wrong-but-valid answers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a125e5c1b3ba24e)
