---
title: "Graphs."
source: "AI by Aakash"
date: 2026-07-31
topic: ai-engineering
tags: [multi-agent, agent-orchestration, claude-code, ai-news, agent-design]
link: "https://www.aibyaakash.com/p/graphs"
gmail_thread: "19fb54a54939c74a"
---

## Summary

Aakash Gupta's weekly AI issue opens with news (Claude Opus 5 at half the price of Fable 5, Anthropic's revenue run-rate, AI labs lobbying to protect open models, voice-mode updates, Block's Buzz and Andrew Ng's OpenWorker, Moonshot and Atoms funding) and then explains "graph engineering". He frames the last few hype cycles as layers (prompt, context, harness, loop, graph): a graph is a multi-agent system where each node has one responsibility and edges define how information flows. He lists seven graph patterns and shows how to ask Claude Code workflows to build a "double diamond" for writing a PRD.

## Key takeaways

- Pick the graph shape from the task: sequential (research, analyse, draft, review), router (send requests to billing, support or a human), parallel (many researchers then a synthesis), orchestrator (planner calls tools), review loop, evaluator gate, and diamond (plan, parallel exploration, independent verification, synthesis).
- Don't default to a single sequential chain: parallelise independent work and add loops only where review or evaluation needs them.
- A useful prompt for an agent workflow states the outcome, the graph types to combine, and which model handles which nodes (for example a strong orchestrator with cheaper sub-agents for easy steps).
- His vibe check: Opus 5 benchmarks close to Fable 5 at half the price but feels like a distilled model; he still uses it heavily as a sub-agent because Fable usage is capped.

## Links

- [Loops for PMs](https://www.news.aakashg.com/p/loops-pms) — Earlier piece on "loops" as the new prompts, the step before graphs in his framing. (not read: fetch limit)
- [Peter Steinberger on graphs](https://x.com/steipete/status/2078277297791189132) — The post that started the "graphs" discussion. (not read: failed)
- [Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) — Anthropic's announcement of Opus 5, priced at $5 input and $25 output per million tokens. (not read: fetch limit)
- [Fable 5](https://www.aibyaakash.com/p/fable-5) — His earlier write-up of Anthropic's top model. (not read: fetch limit)
- [His open-sourced Claude Code setup](https://www.aibyaakash.com/p/i-open-sourced-claude-code-setup) — His Claude Code configuration and workflow. (not read: fetch limit)
- [Anthropic revenue interview](https://www.youtube.com/watch?v=wcV0SRPFK9s) — Video where David Sacks puts Anthropic past $70B ARR. (not read: failed)
- [Year-end revenue estimate](https://x.com/aakashgupta/status/2082830321888956880) — Post citing a $100-150B year-end run-rate estimate. (not read: failed)
- [Claude features ranked Q1 2026](https://www.aibyaakash.com/p/claude-features-ranked-q1-2026) — His earlier prediction that Anthropic would grow 10x again. (not read: fetch limit)
- [AI companies' letter on open models](https://x.com/JensenHuang/status/2080643682408321103) — Letter from major AI companies asking Washington to protect open models. (not read: failed)
- [Leak about a ban on Chinese models](https://x.com/aakashgupta/status/2080858579339469227) — Post on reports the White House considered banning Chinese AI models. (not read: failed)
- [ChatGPT Voice on desktop](https://x.com/OpenAI/status/2080378182469857576) — OpenAI's announcement of voice in the desktop app. (not read: failed)
- [Anthropic updates Claude voice mode](https://techcrunch.com/2026/07/23/anthropic-updates-claude-voice-mode-with-more-capable-models/) — TechCrunch on Claude's voice mode moving to more capable models. (not read: fetch limit)
- [Karpathy on long ramble sessions](https://www.linkedin.com/posts/aagupta_andrej-karpathy-just-told-34m-people-to-activity-7486671343048945664-RquD) — Post on Karpathy saying long spoken sessions work well with agents. (not read: failed)
- [Buzz announcement](https://x.com/jack/status/2079605800998146171) — Jack Dorsey's post on Block's agent-native chat app. (not read: failed)
- [Buzz demo video](https://www.youtube.com/watch?v=_jGSgzBkzrY) — Video showing the open-source chat app. (not read: failed)
- [Moonshot reaches $35B valuation](https://www.bloomberg.com/news/articles/2026-07-29/china-s-moonshot-ai-passes-funding-goal-to-hit-35-billion-value) — Bloomberg on Moonshot raising $3.5B. (not read: paywall)
- [Kimi K3 release](https://x.com/aakashgupta/status/2081988776260510040) — Post on Moonshot releasing all 2.8T parameters of Kimi K3. (not read: failed)
- [Travis Kalanick's robotics company raises $1.7B](https://techcrunch.com/2026/07/22/travis-kalanicks-robotics-company-raises-1-7b-led-by-a16z/) — TechCrunch on Atoms' a16z-led round. (not read: fetch limit)
- [The complete Claude stack for PMs](https://www.news.aakashg.com/p/the-complete-claude-stack-for-pms) — Includes adversarial sub-agents that critique a draft until each approves. (not read: fetch limit)
- [The /goal command in Claude Code](https://www.aibyaakash.com/p/goal-command-claude-code) — Earlier post on goal-driven agent runs, an example of graphs before the name. (not read: fetch limit)
- [Product Growth](https://www.news.aakashg.com/) — His main newsletter, where a longer graphs deep dive is promised. (not read: fetch limit)

## Packages and tools

- [OpenWorker](https://github.com/andrewyng/openworker) — Andrew Ng's open-source, local-first desktop agent that returns finished documents instead of chat replies. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Its workflows and /workflows command build and monitor multi-agent graphs with parallel sub-agents. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — Sponsor; AI code review whose Change Stack orders a PR into grouped, layered summaries with diagrams. · area: ai-llm

## Worth learning next

- Implement router and evaluator-gate patterns in code (for example LangGraph or a small Node.js state machine) rather than only through prompts.
- Cost and latency trade-offs of parallel sub-agents versus a single long-context agent.

## Source

- Issue on the web: https://www.aibyaakash.com/p/graphs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fb54a54939c74a)
