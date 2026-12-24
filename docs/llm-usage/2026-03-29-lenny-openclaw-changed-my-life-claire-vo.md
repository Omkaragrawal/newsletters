---
title: "From skeptic to true believer: How OpenClaw changed my life | Claire Vo"
source: "Lenny's Newsletter"
date: 2026-03-29
topic: llm-usage
tags: [openclaw, ai-agents, personal-agents, agent-security, agent-memory]
link: "https://www.lennysnewsletter.com/p/how-openclaw-changed-my-life-claire-vo"
gmail_thread: "19d39988fcab0aae"
---

## Summary

Lenny's podcast with Claire Vo (host of "How I AI", former product executive and engineer, founder of ChatPRD), who now runs her business, podcast and family logistics with nine OpenClaw agents spread across several Mac Minis and old laptops. Her first attempt went badly (the agent deleted her family calendar), and the episode covers how she set it up safely afterwards: step-by-step installation, keeping it off your main computer, real use cases (family scheduling, inbound sales, podcast prep, course management), why several specialized agents beat one general agent, security risks, and workarounds for browser and memory limits. Lenny's written takeaways are paywalled, so this note is built from the episode outline and its reference list.

## Key takeaways

- Run a local autonomous agent on separate hardware (a spare Mac Mini or old laptop), not your main machine: an early mistake wiped a whole family calendar, and isolation limits the blast radius.
- Split work across several narrow agents (scheduling, sales inbound, podcast prep, courses) rather than one general assistant; each gets a smaller context, fewer permissions and clearer instructions.
- Treat security as part of the setup (what accounts and tools each agent can touch) instead of a reason to avoid agents altogether.
- Expect browser automation and long-term memory to be the weak spots, and plan workarounds such as managed browsers and search APIs (Brave, Exa) instead of free browsing.
- Chat apps like Telegram and WhatsApp are a practical control surface for always-on personal agents.

## Links

- [Episode page: How OpenClaw changed my life](https://www.lennysnewsletter.com/p/how-openclaw-changed-my-life-claire-vo) — The free part lists the topics; Lenny's written takeaways are for paid subscribers.
- [Why OpenClaw feels alive even though it's not](https://x.com/clairevo/status/2017741569521271175) — Claire's post describing the agent as having a "heartbeat but not a brain": scheduled wake-ups make it feel alive without real understanding. (not read: failed)
- [5 OpenClaw agents run my home, finances, and code | Jesse Genet](https://www.youtube.com/watch?v=96Vl8s3EQhk) — Earlier "How I AI" episode with another multi-agent home setup. (not read: failed)
- [OpenClaw-managed browser docs](https://docs.openclaw.ai/tools/browser) — OpenClaw's documentation for its managed browser tool. (not read: fetch limit)
- [How to become a supermanager with AI](https://www.lennysnewsletter.com/p/how-to-become-a-supermanager-with) — Earlier Lenny post on managers using AI to scale feedback and coaching. (not read: fetch limit)
- [How custom GPTs can make you a better manager | Hilary Gridley](https://www.youtube.com/watch?v=xDMkkOC-EhI) — Episode with Whoop's head of core product on custom GPTs for management. (not read: failed)
- [How to debug a team that isn't working: the Waterline Model](https://www.lennysnewsletter.com/p/how-to-debug-a-team-that-isnt-working) — A model for diagnosing team problems from structure upward before blaming individuals. (not read: fetch limit)
- [How I built a 1M+ subscriber newsletter and top 10 tech podcast](https://www.lennysnewsletter.com/p/how-i-built-a-1m-subscriber-newsletter) — Lenny's own story of building the newsletter and podcast. (not read: fetch limit)
- [Marc Andreessen: The real AI boom hasn't even started yet](https://www.lennysnewsletter.com/p/marc-andreessen-the-real-ai-boom) — Earlier episode on why AI's impact is just starting. (not read: fetch limit)
- [Executive Playbook for AI in Engineering, Product, and Design](https://maven.com/clairevo/ai-native-epd-org) — Claire Vo's course on running AI-native EPD organizations. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://openclaw.ai/) — Open-source, locally run autonomous agent with scheduled "heartbeats", chat-app control and tool access. · area: ai-llm
- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's desktop agent for non-coding knowledge work. · area: ai-llm
- [ChatPRD](https://www.chatprd.ai) — AI assistant for writing product requirement docs. · area: ai-llm
- [Brave Search API](https://brave.com/search/api/) — Web search API used to give agents search without browser scraping. · area: ai-llm
- [Exa](https://exa.ai) — Search API built for AI agents and LLM retrieval. · area: ai-llm
- [ChatGPT Atlas](https://chatgpt.com/atlas) — OpenAI's AI browser. · area: ai-llm
- [Perplexity Comet](https://www.perplexity.ai/comet) — Perplexity's AI-native browser. · area: ai-llm
- [Fin](https://fin.ai) — Intercom's AI customer-service agent. · area: ai-llm
- [Buffer](https://buffer.com) — Social media scheduling tool driven by one of the agents. · area: utilities
- [Telegram](https://telegram.org) — Messaging app used as an agent control channel. · area: utilities

## Worth learning next

- Sandboxing local agents: separate machines or VMs, scoped OAuth tokens and read-only defaults.
- Designing multi-agent setups with narrow roles and permissions instead of one do-everything assistant.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-openclaw-changed-my-life-claire-vo
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d39988fcab0aae)
