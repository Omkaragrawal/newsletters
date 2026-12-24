---
title: "The Product Engineer Company: How Portkey Works and Builds Its Product"
source: "Engineering Leadership"
date: 2026-06-01
topic: engineering-career
tags: [product-engineering, engineering-culture, ai-gateway, hiring, case-study]
link: "https://newsletter.eng-leadership.com/p/the-product-engineer-company-how"
gmail_thread: "19e828daae5f80e9"
---

## Summary

Gregor Ojstersek talks with Vrushank Vyas (Head of GTM and CS) about how Portkey, the AI gateway company being acquired by Palo Alto Networks, builds its product. The 32-person company has 24 engineers, no product managers and one designer; engineers own features end to end, from building and UI to docs, customer support and debugging calls. The stack is mostly Node.js with TypeScript, and the team is moving context into markdown files in the repo so agents can use it. The piece covers their two internal agents, how they say no to features, a "barbell" engineering org, about 40% AI-generated code, and a 5 to 6 round hiring process that allows AI in technical rounds.

## Key takeaways

- Infrastructure-heavy work gets less AI speed-up: about 40% of Portkey's code is AI-generated, lower than product-focused teams, because changes are complex and mistakes costly; OpenAI's data platform team reported the same pattern.
- Say no to adjacent products: customers asked for evals inside the gateway, but Portkey declined because evals belong to the development workflow and would become a separate product with its own roadmap; the bar is that every feature must scale to trillions of tokens a day on one shared build with no custom branches.
- Put context where agents can read it: they plan to replace some external tools with plain `.md` files in the GitHub repo, and most staff have custom Claude Code skills.
- Agents on the Claude Agent SDK: one turns customer call transcripts into drafted follow-up emails sent after a Slack approval; "Dagger" watches 1,600+ models across 80+ providers for pricing and API changes and opens PRs automatically.
- Direction over roadmap: strategic themes (AI gateway, then MCP gateway, then agent gateway) instead of a fixed yearly plan, because AI moves too fast.
- Barbell org: reliability-focused infrastructure engineers on one end, fast prototypers on the other; generalists or deep specialists do better than people in the middle.
- Hiring: senior-leaning, 5 to 6 rounds including an on-site "super day"; using AI is a positive signal in technical tasks but not in behavioural conversations.

## Links

- [Portkey](https://portkey.ai) — The company profiled: AI gateway, observability, guardrails, governance and prompt management for teams building AI products. (not read: fetch limit)
- [Palo Alto Networks to acquire Portkey](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-portkey-to-secure-the-rise-of-ai-agents) — Press release positioning the AI gateway as a control plane for securing agents. (not read: fetch limit)
- [How OpenAI's Codex team works and leverages AI](https://newsletter.eng-leadership.com/p/how-openais-codex-team-works-and) — Earlier article in the same company-culture series. (not read: fetch limit)
- [How an AI-native startup from SF works and builds its product](https://newsletter.eng-leadership.com/p/how-an-ai-native-startup-from-sf) — Earlier deep dive into an all-on-site SF startup, contrasted with Portkey's mostly India-based team. (not read: fetch limit)

## Packages and tools

- [Portkey Gateway](https://github.com/Portkey-AI/gateway) — Open-source AI gateway routing requests to many LLM providers, built on Node.js and TypeScript. · area: ai-llm
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — SDK for building agents on Claude; powers Portkey's transcript and pricing agents. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent most Portkey staff use with custom skills. · area: ai-llm
- [Linear](https://linear.app) — Issue tracking used alongside Notion, some of which they plan to replace with repo markdown. · area: utilities

## Worth learning next

- Read Portkey's open-source gateway code as a Node.js/TypeScript reference for multi-provider LLM routing and cost metering.
- Try moving team context (runbooks, decisions, conventions) into repo markdown and see whether agent output improves.
- Build a small agent that watches a provider's pricing page and opens a PR when it changes.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/the-product-engineer-company-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e828daae5f80e9)
