---
title: "Cursor harnesses $60 billion"
source: "The New Stack"
date: 2026-05-01
topic: llm-usage
tags: [digest, cursor, agent-harness, coding-agents, mcp, incident-response]
link: "https://info.thenewstack.io/tns-weekly-update-518"
gmail_thread: "19de3a513282dd04"
---

## Summary

The New Stack weekly update, issue 518. The lead argues that Cursor is positioning itself as a harness company rather than an IDE: in one week it shipped the Cursor SDK and published a long read on its agent harness, following its CEO's "third era" essay and a partnership with SpaceX to train its Composer models on xAI's Colossus. Google telling The New Stack it does not care which coding tool developers use reinforces the point that models are commoditising. Other picks cover AI pricing splitting the market, low developer trust in AI for incident response, executives vibe-coding their own tools, an AWS Bedrock podcast on MCP, and Poolside's new free coding models.

## Key takeaways

- Cursor's bet is that the model becomes a commodity and the orchestration layer around it (context, tools, retries, review loops) is the product; the SDK exposes that harness for use in CI, backends and other products.
- Only 37% of developers trust AI for incident response, while PagerDuty research puts outages at about $300,000 an hour, so AI ops tooling must earn trust through explainable, reversible actions.
- AI model pricing is splitting into premium frontier models and cheap open-weight ones, squeezing the middle; route work by task difficulty instead of picking one model.
- Executives now build their own agents and dashboards with coding tools, which creates shadow-IT and maintenance risk for engineering teams.
- Poolside's Laguna M.1 and Laguna XS.2 coding models launched free on OpenRouter.

## Links

- [Cursor's $60 billion bet is on the harness, not the model](https://thenewstack.io/cursor-sdk-harness/) — Matt Burns on the Cursor SDK, the harness write-up and why Cursor sees the harness as the durable product. (not read: fetch limit)
- [The disappearing AI middle class](https://thenewstack.io/disappearing-ai-middle-class/) — How OpenAI's and DeepSeek's opposite pricing bets are splitting the market and what developers should do about it. (not read: fetch limit)
- [Why only 37% of developers trust AI for incident response](https://thenewstack.io/fix-developer-burnout-outages/) — PagerDuty research on outage costs and burnout, and how AI automation could improve reliability. (not read: fetch limit)
- [Meet the executives vibe-coding their own tools](https://thenewstack.io/vibe-coding-ceos-executives-ai-agents/) — CEOs and senior leaders building agents, dashboards and production systems with AI coding tools, without developers. (not read: fetch limit)
- [How AWS Bedrock is shaping Model Context Protocol](https://thenewstack.io/mcp-summit-aws-bedrock/) — The New Stack Makers episode with AWS Bedrock's Luca Chang at the 2026 MCP Summit on Amazon's open-source MCP contributions. (not read: fetch limit)
- [Poolside Laguna XS.2 on OpenRouter](https://openrouter.ai/poolside/laguna-xs.2:free) — Poolside's smaller coding model, free on OpenRouter alongside the base M.1 model (via the Cautious Optimism partner piece). (not read: fetch limit)

## Packages and tools

- [Cursor SDK](https://cursor.com/blog/typescript-sdk) — TypeScript SDK to run Cursor's coding agents from CI, backends or your own product · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Model routing API; hosts Poolside's Laguna models free · area: ai-llm
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS managed model service; contributes to MCP · area: ai-llm

## Worth learning next

- What an agent harness actually contains (context assembly, tool calls, retries, verification) and how to build a thin one around a model in Node.js.
- Designing AI-assisted incident response that proposes actions with evidence and keeps a human approval step.

## Source

- Issue on the web: https://info.thenewstack.io/tns-weekly-update-518
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de3a513282dd04)
