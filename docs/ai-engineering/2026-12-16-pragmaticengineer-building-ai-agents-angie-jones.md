---
title: "Building AI agents with Angie Jones"
source: "The Pragmatic Engineer"
date: 2026-12-16
topic: ai-engineering
tags: [agents, mcp, agent-skills, ai-adoption, agent-evals]
link: "https://newsletter.pragmaticengineer.com/p/building-ai-agents-with-angie-jones"
gmail_thread: "1a27fd6f6c91380a"
---

## Summary

A podcast episode with Angie Jones, now at the Agentic AI Foundation and a maintainer of Block's open-source Goose agent. She explains why 95% AI adoption at Block barely moved shipping speed until agents took on whole tickets, her mental model of agent building blocks, skills vs MCP vs AGENTS.md, testing agents with unit tests plus evals, red-teaming, and her advice that engineers should start building agents from scratch.

## Key takeaways

- High adoption isn't impact: at Block about 95% of roughly 3,500 engineers used AI but velocity stayed flat, because most use was autocomplete; productivity rose only once agents became sprint-team members picking up tickets in Slack and CI.
- A maturity ladder for teams: 0 not using, 1 autocomplete, 2 conversational, 3 delegating part of a task, 4 delegating whole pieces of work, 5 the agent picks and ships its own work.
- Agent building blocks: the loop (harness), a stateless non-deterministic model, system instructions, tools (CLIs and MCP servers), and context plus memory for what doesn't fit in the window.
- Skills vs MCP: MCP gives capability (calling APIs, running commands, querying databases with real permissions); skills give process and knowledge (team conventions and workflows for using those tools well).
- Goose was the first MCP client, built by Block with Anthropic as design partner; MCP, AGENTS.md and Goose now sit in the Agentic AI Foundation (300+ members).
- Her advice: pick a framework (she likes Mastra) and build an agent that does anything except coding, to learn how to build and reason about agents rather than only use them.

## Links

- [Building AI agents with Angie Jones](https://newsletter.pragmaticengineer.com/p/building-ai-agents-with-angie-jones) — The episode page with transcript, ten takeaways and timestamps. (not read: from issue text)
- [Did Skills Kill MCP?](https://angiejones.tech/did-skills-kill-mcp/) — Argues the two are complementary: MCP for capability and real integrations with permissions, skills for documenting process and domain knowledge.
- [The Reality of Testing in an Artificial World](https://angiejones.tech/the-reality-of-testing-in-an-artificial-world/) — Her 2018 post arguing AI systems need far more testing than deterministic software. (not read: from issue text)
- [Skill Issue: Why Your AI Agent Still Sucks (All Things Open 2026)](https://2026.allthingsopen.org/sessions/skill-issue-why-your-ai-agent-still-sucks) — Conference session on why agents underperform. (not read: from issue text)
- [Building an Autonomous Engineering Org (AI Engineer talk)](https://ai.engineer/talks/building-an-autonomous-engineering-org) — Talk on making agents part of an engineering organisation. (not read: from issue text)
- [System designers now](https://mega.dev/system-designers-now) — Essay referenced on engineers becoming system designers in the agent era. (not read: from issue text)
- [Welcome to Gas Town (Steve Yegge)](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — Yegge's piece including his levels of AI adoption. (not read: from issue text)
- [The great engineering leader career break](https://newsletter.pragmaticengineer.com/p/the-great-engineering-leader-career-break) — Gergely's deep dive on engineering leaders taking career breaks. (not read: from issue text)
- [Test Automation University](https://testautomationu.applitools.com/) — Free test automation courses Angie created. (not read: from issue text)
- [Agentic AI Foundation](https://aaif.io/) — The open-source foundation founded by Anthropic, OpenAI and Block that hosts MCP, AGENTS.md and Goose. (not read: from issue text)
- [Linux Foundation announces the Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-Agentic-ai-foundation) — The formation announcement. (not read: from issue text)
- [MCP spec release with a stateless protocol core](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — The MCP specification release that made the protocol core stateless. (not read: from issue text)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) — Standard list of web application security risks, referenced for agent security. (not read: from issue text)
- [OWASP GenAI Security Project](https://genai.owasp.org/) — OWASP's guidance on LLM and agent security risks. (not read: from issue text)
- [Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) — TypeSafe AI's decision model mentioned in the episode. (not read: from issue text)

## Packages and tools

- [goose](https://github.com/block/goose) — Block's open-source Rust AI agent, the first MCP client. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting agents to tools. · area: ai-llm
- [AGENTS.md](https://agents.md/) — Convention for repo-level instructions to coding agents. · area: ai-llm
- [Agent Skills](https://agentskills.io/home) — Open format for packaging agent workflows as skills. · area: ai-llm
- [Mastra](https://mastra.ai/) — TypeScript agent framework Angie recommends for building a first agent. · area: ai-llm
- [Applitools](https://applitools.com/) — Visual testing platform behind Test Automation University. · area: testing

## Worth learning next

- Build a small non-coding agent in TypeScript with Mastra, with one MCP tool and one skill, plus an eval set.
- Map OWASP GenAI risks (prompt injection, excessive agency) onto a Node.js agent's tools.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-ai-agents-with-angie-jones
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27fd6f6c91380a)
