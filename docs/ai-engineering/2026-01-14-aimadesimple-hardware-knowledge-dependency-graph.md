---
title: "a16z Founder on How to unlock extra capacity for hardware development"
source: "Artificial Intelligence Made Simple"
date: 2026-01-14
topic: ai-engineering
tags: [knowledge-management, dependency-graphs, hardware, ai-product, ai-adoption]
link: "https://www.artificialintelligencemadesimple.com/p/a16z-founder-on-how-to-unlock-extra"
gmail_thread: "19bb989570a4937d"
---

## Summary

A companion guide to a livestream with the founder of EverCurrent (an a16z Speedrun company) on why hardware teams have not seen AI productivity gains. The argument: software keeps its knowledge in one place (the repo, commits, explicit dependencies), while hardware spreads it across MCAD, ECAD, PLM, ERP, Jira, Confluence and people's heads, so the dependency graph between decisions is implicit and lossy. PLM tools record what was decided, not why or on what assumptions, so a changed requirement (say 100 kg to 150 kg payload) can't be traced to the decisions it invalidates. EverCurrent's bet is an LLM-driven layer that ingests these tools, extracts decisions and assumptions, builds the dependency graph and proactively flags downstream conflicts, with "what if" decision simulation as the long-term goal.

## Key takeaways

- Retrieval over documents is table stakes; the differentiated layer is extracting decisions, their assumptions and their dependencies so a change can be traced forward to what it invalidates.
- Record systems (PLM, ticket history) capture what and when; reasoning systems also capture why and on which assumptions. Without the why, post-mortems can't reconstruct causal chains.
- Documentation fails as an incentive problem, not a discipline problem: the cost of skipping it is spread across the org and the future, the benefit is immediate to the skipper. Automate capture from normal work artifacts instead of asking for more docs.
- Frequent heroics (driving parts to the airport) are symptoms of process failure; work that quietly prevents crises stays invisible unless you design for it.
- Enterprise AI sold top-down still has to win individual users by removing tedious coordination work, or mandated adoption fades.
- Institutional knowledge compounds; teams that capture decision context early learn faster across product generations.

## Packages and tools

- [EverCurrent](https://evercurrent.ai) — AI platform that ingests hardware-team tools to track decisions, dependencies and change impact · area: ai-llm

## Worth learning next

- Modelling decisions and assumptions as a graph (for example ADRs linked to requirements) and tracing change impact in a software org.
- Knowledge-graph-backed RAG versus plain vector retrieval when "why" and "what depends on this" matter.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/a16z-founder-on-how-to-unlock-extra
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb989570a4937d)
