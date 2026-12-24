---
title: "We interview an AI CEO! (10 Questions for AI Leaders: Sean Blanchfield)"
source: "Mindstream"
date: 2026-04-12
topic: ai-engineering
tags: [enterprise-ai, agent-security, agent-reliability, ai-news, openclaw]
link: "https://www.mindstream.news/p/we-interview-an-ai-ceo"
gmail_thread: "19d8238cc3578d47"
---

## Summary

Mindstream's weekly issue leads with an interview with Sean Blanchfield, co-founder and CEO of Jentic (a platform for connecting AI agents to APIs safely) and earlier co-founder of Demonware and PageFair. He talks about the leverage one person gets from orchestrating agents, an "agent experience" take on API-first design, the five blockers to enterprise agent rollouts, and his experience with an always-on OpenClaw agent that pushed him to build what it needed. The weekly roundup covers the Claude Code source leak, Visa's AI tools for card disputes, a neuro-symbolic robotics result, Anthropic ending use of Claude Code subscription limits through third-party tools like OpenClaw, the Zero Shot fund, Google's offline Eloquent dictation app, OpenAI's policy paper suggesting a four-day week, Perplexity passing $450M ARR, OpenAI pausing Stargate UK, and Meta's Muse Spark. The poll and AI art sections are left out. The fetch budget had run out, so link bullets are from the issue's text.

## Key takeaways

- Five blockers to enterprise agents: integration (real systems with scattered credentials and wrong docs), security (no system of record for what an agent may do; never hand it raw credentials), reliability (demo success isn't production success, so test in pre-production simulation sandboxes), compliance (reproducible, auditable workflows) and maintainability (managing fleets running thousands of workflows).
- "Agent experience" extends developer experience: APIs need to be discoverable and understandable by agents, callable reliably, and tolerant of change, not just pleasant for humans.
- Give agents fine-grained, revocable permissions with audit logs instead of sharing a human's credentials.
- Blanchfield expects the work left for people to be governance and judgment, making them feel more accountable for what ships under their name.
- Pricing shifts matter for agent builders: Anthropic moved third-party tool use of Claude Code subscriptions to pay-as-you-go.

## Links

### Interview

- [Jentic](https://jentic.com/) — Blanchfield's company, which connects AI agents to APIs with controlled access. (not read: fetch limit)

### This week in AI

- [Claude Code's source code leaked](https://www.mindstream.news/p/uh-oh-claude-source-code-is-now-public) — About 512,000 lines leaked, including a hidden pet feature and a background agent called KAIROS, and it was copied widely within hours. (not read: fetch limit)
- [Visa's AI fix for credit card disputes](https://www.mindstream.news/p/visa-s-ai-fix-for-credit-card-disputes) — Six AI tools aimed at the 106 million disputes Visa handled in 2025, from early fraud detection to faster resolution. (not read: fetch limit)
- [The smartest thing here might be using less](https://www.mindstream.news/p/the-smartest-thing-here-might-be-using-less) — A neuro-symbolic system solved a robotics puzzle with 95% accuracy in 34 minutes, versus a day and a half for standard models. (not read: fetch limit)
- [Claude Code users just got the pay-as-you-go memo](https://www.mindstream.news/p/claude-code-users-just-got-the-pay-as-you-go-memo) — Subscribers can no longer spend their plan limits through third-party tools like OpenClaw. (not read: fetch limit)
- [OpenAI alumni are putting money into AI](https://www.mindstream.news/p/openai-alumni-are-putting-money-into-ai) — Zero Shot, a $100M fund from ex-OpenAI staff for automation and robotics startups. (not read: fetch limit)
- [Google is coming for the AI dictation crowd](https://www.mindstream.news/p/google-is-coming-for-the-ai-dictation-crowd) — Eloquent, a free offline iPhone dictation app that strips filler words and polishes transcripts. (not read: fetch limit)
- [The five-day work week may start looking shaky](https://www.mindstream.news/p/the-five-day-work-week-may-start-looking-shaky-title) — An OpenAI policy paper suggests a four-day week, better pensions and childcare as AI reshapes work. (not read: fetch limit)
- [Pushing past chatbot territory](https://www.mindstream.news/p/pushing-past-chatbot-territory) — Perplexity's revenue rose 50% in a month to over $450M ARR as it moves from search to agents. (not read: fetch limit)
- [One of the UK's biggest AI projects just stalled](https://www.mindstream.news/p/one-of-the-uk-s-biggest-ai-projects-just-stalled) — OpenAI paused Stargate UK over energy costs and copyright policy uncertainty. (not read: fetch limit)
- [Muse Spark could put Meta back on the map](https://www.mindstream.news/p/muse-spark-could-put-meta-back-on-the-map) — Meta Superintelligence Labs' first model, pitched as competitive with the leading labs. (not read: fetch limit)

## Packages and tools

- [Jentic](https://jentic.com/) — Platform for giving AI agents safe, permissioned access to APIs; Jentic Mini is a self-hosted version. · area: ai-llm
- [OpenClaw](https://www.npmjs.com/package/openclaw) — Open-source, always-on personal agent platform. · area: ai-llm

## Worth learning next

- Design a permission layer for an agent calling your Node.js APIs: scoped tokens per agent, audit logs and a kill switch.
- Make one internal API "agent-ready": accurate OpenAPI spec, clear error messages and stable versioning.

## Source

- Issue on the web: https://www.mindstream.news/p/we-interview-an-ai-ceo
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8238cc3578d47)
