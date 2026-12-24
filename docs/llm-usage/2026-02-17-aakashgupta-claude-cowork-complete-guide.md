---
title: "You Should Be Using Claude Cowork: Complete Guide"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-17
topic: llm-usage
tags: [claude, computer-use, browser-automation, agent-skills, ai-workflows, ai-news]
link: "https://www.news.aakashg.com/p/you-should-be-using-claude-cowork-465"
gmail_thread: "19c6867143c722db"
---

## Summary

The AI Update opens with the week's news (ByteDance's Seedance 2.0 video model, new Chinese open models Qwen-3.5, GLM-5 and MiniMax-M2.5, Deep Research moving to GPT-5.2, Anthropic safety researcher departures, Anthropic's $30B raise at a $380B valuation) and then gives a deep guide to Claude Cowork a month after launch. The guide walks through the features shipped since: Claude add-ins inside Excel and PowerPoint, Claude in Chrome using your real browser session, scheduled tasks and recorded shortcuts, Anthropic's 11 open-source Cowork plugins, and running several Cowork tasks in parallel, each with example prompts.

## Key takeaways

- Write agent prompts as a full spec of the end state: input folder, fields to extract, output file name, sheets, charts and where to save, then rerun the same prompt as new inputs arrive (for example receipts to a categorised `Transactions_2026.xlsx` with a pivot and a chart).
- Claude in Excel reads every tab, formula and dependency and cites cells in its explanations, so you can check its logic; Claude in PowerPoint reads the slide master first, so generated slides keep the company template.
- The browser agent's edge is using your signed-in session (Gmail, CRM, dashboards), unlike agents that browse logged out; the same power means you should pre-approve which actions it may take and let it stop on high-risk steps.
- Scheduled tasks (daily or weekly) and recorded shortcuts, where it watches you do a workflow once while you narrate, turn repeated browsing chores like competitor changelog checks into unattended jobs.
- Cowork plugins bundle skills, slash commands, MCP connectors and sub-agents for one business function; they are open source and editable, so you can adapt one to your own domain.
- Splitting independent workstreams across parallel tabs, each with its own context and MCP connectors, removes the sequential research-analyse-format bottleneck.

## Links

### News and resources

- [Andrej Karpathy's microgpt](https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95) — A complete, dependency-free GPT in about 243 lines of Python covering training loop, inference, optimiser and attention. (not read: fetch limit)
- [AI Doesn't Reduce Work, It Intensifies It (HBR)](https://store.hbr.org/product/ai-doesn-t-reduce-work-it-intensifies-it/H0929G) — Harvard Business Review research arguing AI tools raise workload and pace instead of freeing time, relevant to managers rolling out AI. (not read: fetch limit)
- [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) — Anthropic's open-source repo of Cowork plugins (skills, commands, connectors and sub-agents per business function). (not read: fetch limit)

## Packages and tools

- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's desktop agent that works on local files, the browser and connected apps, now with plugins, scheduled tasks and Windows support. · area: ai-llm
- [Claude in Chrome](https://claude.com/chrome) — Browser extension agent that acts inside your signed-in Chrome session, with scheduled tasks and recorded shortcuts. · area: ai-llm
- [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) — Open-source Cowork plugins such as finance, product and data exploration. · area: ai-llm
- [microgpt](https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95) — Minimal educational GPT implementation in plain Python. · area: ai-llm
- [Seedance 2.0](https://seed.bytedance.com/) — ByteDance's video generation model, praised for motion consistency and controllability. · area: ai-llm

## Worth learning next

- Write one scheduled agent job for a weekly chore (dependency changelogs, AWS cost report) with a precise output spec.
- Read microgpt end to end to cement how attention, the training loop and sampling fit together.
- Look at how a Cowork plugin packages skills plus MCP connectors, as a model for packaging your own team's agent tooling.

## Source

- Issue on the web: https://www.news.aakashg.com/p/you-should-be-using-claude-cowork-465
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6867143c722db)
