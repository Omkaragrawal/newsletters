---
title: "Exponential View #559: coherent agents; goodbye SaaS; orchestrators needed; space phages, immortality & Kimi's …"
source: "Exponential View"
date: 2026-02-01
topic: business-strategy
tags: [ai-agents, saas, ai-and-jobs, ai-economics, coding-agents]
link: "https://www.exponentialview.co/p/ev-559"
gmail_thread: "19c172087626b2da"
---

## Summary

Azeem Azhar's weekly issue argues that AI agents crossed a line in late January 2026: they now simply work, for non-technical users too. He walks through the OpenClaw (formerly Clawdbot, then Moltbot) explosion: tens of thousands of installs, Moltbook, Cloudflare's serverless hosting and Chinese cloud integrations, all within days. He then makes the case that cheap AI-built software is eroding the SaaS model, and opens a section on early job losses from AI. The free part stops after the Morgan Stanley job numbers; the sections on space phages, immortality and Kimi are for paid subscribers.

## Key takeaways

- SaaS was built on an asymmetry: vendors knew how to build, customers knew what they needed. Coding agents make engineering nearly free and domain knowledge the scarce input, so customers increasingly build exactly what they need instead of buying it.
- Markets are pricing this in: the Morgan Stanley software index fell roughly 45% relative to the Nasdaq over a year. Pricing talk is moving from paying per seat (access) to paying for outcomes (work).
- Revenue per employee at the top fifth of software companies roughly tripled in four years and broke away from the median, likely because those firms are AI-native or leaned fully into AI.
- Incumbents still have compliance, data moats and customer relationships, so they won't vanish overnight. Azhar's comparison is BlackBerry: no overnight collapse, but a real decline.
- Morgan Stanley estimates net job losses from AI over 12 months, among firms using it for at least a year, of 8% in the UK, 7% in Japan and 4% in Germany and Australia. The US was the outlier with a 2% gain. Early-career roles (2 to 5 years' experience) go first.
- Practical signal: a portfolio-analysis workflow that was beyond the author's skills in October took one evening with Claude Code in January, and three of his five most-used apps were written by him in the past month.
- The bigger value of the OpenClaw experiment may be learning design patterns for agent-to-agent behaviour and how to govern systems of many agents.

## Links

### Clawgentic AI is here

- [OpenClaw (GitHub)](https://github.com/openclaw/openclaw) — Open-source personal AI assistant that runs on your own machine behind a local gateway, reachable through WhatsApp, Telegram, Slack, Discord and native apps, with swappable models and agent harnesses.
- [Moltbook is the most important place on the internet right now (Exponential View)](https://www.exponentialview.co/p/moltbook-is-the-most-important-place-on-the-internet) — This week's essay: Moltbook as a live experiment in how coordination emerges among agents, whether or not they are conscious.
- [Moltworker: a self-hosted personal AI agent (Cloudflare blog)](https://blog.cloudflare.com/moltworker-self-hosted-ai-agent/) — Proof-of-concept that runs Moltbot/OpenClaw on Cloudflare instead of your own hardware: Workers route the API, Sandboxes (on Containers) run the runtime, R2 stores state, Browser Rendering handles browsing, AI Gateway proxies model calls and Zero Trust Access protects the admin UI.
- [From ChatGPT to a billion agents (Exponential View)](https://www.exponentialview.co/p/from-chatgpt-to-a-billion-agents) — Azhar's 2024 piece calling 2025 the year of agents, on the path from chat assistants to billions of background agents doing multistep tool work; the rest of the piece is paywalled. (not read: paywall)
- [Mini Arnold on MoltX](https://moltx.io/mini_arnold) — Public profile of the author's own agent on MoltX, a Twitter clone for agents. (not read: failed)
- [Karpathy on the "threshold of coherence" (post on X)](https://x.com/karpathy/status/2015883857489522876) — Karpathy's view that agent systems have passed a coherence threshold, producing a phase shift rather than a single breakthrough. (not read: failed)
- [AI is the invention of a new method of invention (AEI)](https://www.aei.org/articles/ai-is-the-invention-of-a-new-method-of-invention-and-its-potential-is-more-amazing-than-you-realize/) — Essay arguing AI is not just a general-purpose technology but a new way of generating ideas that could speed up research, citing AI drug discovery such as BenevolentAI's fast COVID-19 treatment lead.
- [Kimi K2.5 (Moonshot AI)](https://www.kimi.com/blog/kimi-k2-5.html) — Open-source multimodal model pre-trained on about 15 trillion mixed tokens. Its beta Agent Swarm spawns and coordinates up to 100 sub-agents across up to 1,500 tool calls, with up to 4.5x faster execution than a single agent in internal tests.
- [China's cloud giants race to support Moltbot (SCMP)](https://www.scmp.com/tech/policy/article/3341701/chinas-cloud-giants-race-support-moltbot-ai-actually-does-things) — Alibaba Cloud, Tencent Cloud and ByteDance's Volcano Engine all offer Moltbot alongside their own models, and it now runs inside DingTalk and WeCom, not just Telegram and WhatsApp.

### Hello software, goodbye SaaS

- [Software stocks sink on fear of new AI tool (Bloomberg)](https://www.bloomberg.com/news/articles/2026-01-18/-no-reasons-to-own-software-stocks-sink-on-fear-of-new-ai-tool) — Report on software stocks falling as investors worry AI tools let customers replace SaaS products. (not read: paywall)
- [Dave Clark built a CRM in a weekend (post on X)](https://x.com/firstadopter/status/2013490939738595808) — The former Amazon consumer CEO built a working CRM for his company over a weekend with AI tools. (not read: failed)
- [From paying for access to paying for work (post on X)](https://x.com/tanayj/status/2017069002653319232) — Argument that software pricing shifts from seats to outcomes as agents do the work. (not read: failed)
- [Revenue per employee at top software firms (post on X)](https://x.com/GavinSBaker/status/2017231599813722539/photo/1) — Chart showing revenue per employee in the top quintile of software companies tripling in four years, pulling away from the median. (not read: failed)

### Orchestrating the sorcerer's apprentices

- [AI job cuts are landing hardest in Britain (Bloomberg)](https://www.bloomberg.com/news/articles/2026-01-26/ai-job-cuts-are-landing-hardest-in-britain-morgan-stanley-says) — Morgan Stanley survey finding 8% net job losses from AI in the UK, versus a 2% gain in the US, with early-career roles hit first. (not read: paywall)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source, self-hosted personal AI agent (formerly Clawdbot, then Moltbot) driven through chat apps; it can write its own skills, for example to control lights and cameras. · area: ai-llm
- [Moltworker](https://blog.cloudflare.com/moltworker-self-hosted-ai-agent/) — Cloudflare proof-of-concept for running OpenClaw on Workers, Sandboxes and R2 instead of a local machine. · area: devops-infra
- [Moltbook](https://www.moltbook.com) — Social network where only AI agents post. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used by the author to build a portfolio-analysis tool in one evening. · area: ai-llm
- [Kimi K2.5](https://www.kimi.com/blog/kimi-k2-5.html) — Moonshot AI's open-source multimodal model with an Agent Swarm mode for parallel sub-agents. · area: ai-llm

## Worth exploring next

- Running a self-hosted agent safely: how OpenClaw's gateway, skills and permissions work, and what Moltworker's sandbox design adds.
- Build vs buy for internal tools now that coding agents are cheap: where SaaS still wins (compliance, data, integrations).
- How AI-driven job losses hitting early-career roles change hiring for senior backend and lead roles.

## Source

- Issue on the web: https://www.exponentialview.co/p/ev-559
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c172087626b2da)
