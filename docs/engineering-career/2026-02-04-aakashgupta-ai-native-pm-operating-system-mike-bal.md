---
title: "How to Build An AI Native PM Operating System with Mike Bal"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-04
topic: engineering-career
tags: [ai-pm, mcp, ai-workflows, cursor, context-switching]
link: "https://www.news.aakashg.com/p/mike-bal-podcast"
gmail_thread: "19c254357752270c"
---

## Summary

Podcast episode and write-up with Mike Bal, head of product and AI at David's Bridal, on running product work from one "operating system" instead of hopping between tools. Cursor (for anything code or prototype) and Claude Desktop (for PRDs, analysis and research synthesis) sit at the centre and reach Jira, Confluence, Figma, GitHub, Notion, Render, Supabase and Sanity through MCP connectors. Heavy research runs separately in Manus and is vetted before it enters the core projects. Four workflows show it in practice: checking a Figma design against an old PRD, analysing exported Clarity session data, building and deploying a product-photo recolouring app via Render's MCP, and migrating a spreadsheet into Sanity CMS.

## Key takeaways

- Keep unvetted research out of your main agent context: LLMs anchor on whatever you feed them (his "conspiracy theorist LLM" problem), so research and QA run separately and only validated findings become canonical context.
- Connecting existing tools to one agent via MCP sidesteps slow corporate tool approvals: you need access to Cursor or Claude Desktop, not a new SaaS licence for each job.
- MCPs fall into three groups: SaaS connectors (Figma, Jira, Confluence, GitHub), developer MCPs (Render, Supabase, Sanity) that let non-engineers deploy and migrate, and local ones like a memory MCP that carries facts across projects.
- Cost example: recolouring a dress photo with an image model costs about $0.04, replacing an agency that handled one product a month; the app was built and deployed in a morning.
- For analytics without an MCP, exporting CSVs and asking the agent for drop-off points and charts turns hours of pivot tables into minutes.
- His product opinion: exposing context-window limits to users is poor design; tools should manage context behind the scenes.

## Links

- [Episode on YouTube](https://youtu.be/1C0daBcDBig) — The full conversation with Mike Bal. (not read: failed)
- [Claude Code episode](https://www.youtube.com/watch?v=59gy_24KIVE) — Earlier video linked where Claude Code is mentioned as the "coding buddy". (not read: failed)
- [How Figma grows](https://www.news.aakashg.com/p/how-figma-grows) — Earlier growth breakdown of Figma, linked from the Figma mention. (not read: fetch limit)
- [How Cursor grows](https://www.news.aakashg.com/p/how-cursor-grows) — Earlier growth breakdown of Cursor. (not read: fetch limit)
- [AI prototyping tutorial](https://www.news.aakashg.com/p/ai-prototyping-tutorial) — Compares Lovable, Bolt, v0 and Replit for PM prototyping on speed, UI quality and full-stack support (Lovable for non-technical PMs, Bolt for speed); tutorials are paywalled.
- [Product requirements documents](https://www.news.aakashg.com/p/product-requirements-documents-prds) — Guide to writing PRDs. (not read: fetch limit)
- [MCP explainer video](https://www.youtube.com/watch?v=a9wO6GSAoGk) — Video linked where MCP is introduced. (not read: failed)

### Related content

- [AI product strategy](https://www.news.aakashg.com/p/ai-product-strategy) — Earlier post on AI product strategy. (not read: fetch limit)
- [How to build AI products](https://www.news.aakashg.com/p/how-to-build-ai-products) — Earlier guide to building AI products. (not read: fetch limit)
- [AI agents for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — Guide to agent concepts, the path from ReAct to MCP, four categories of agent tools and consumer agents; the no-code agent section is paywalled.
- [AI prototyping for PMs](https://www.news.aakashg.com/p/ai-prototyping-for-pms) — Podcast episode on prototyping with AI. (not read: fetch limit)
- [How to become an AI PM](https://www.news.aakashg.com/p/how-to-become-an-ai-pm) — Career guide for moving into AI product management. (not read: fetch limit)
- [Everything you need to know about AI](https://www.news.aakashg.com/p/everything-you-need-to-know-about) — Broad AI primer episode. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com/) — AI editor used as the hub for code and prototype work, with MCP connections. · area: ai-llm
- [Claude Desktop](https://claude.ai/download) — Anthropic's desktop app with MCP connectors, used for PRDs, analysis and research synthesis. · area: ai-llm
- [Manus](https://manus.im/) — Agentic research tool that returns several traceable deliverables per task. · area: ai-llm
- [Figma MCP server](https://help.figma.com/hc/en-us/articles/32132100833559) — Lets agents load Figma designs by URL. · area: frontend-ui
- [Render MCP server](https://render.com/docs/mcp-server) — Deploy and manage Render services from an agent. · area: devops-infra
- [Supabase MCP](https://supabase.com/docs/guides/getting-started/mcp) — Query and manage Supabase databases from an agent. · area: databases-orms
- [Sanity MCP](https://www.sanity.io/docs/compute-and-ai/mcp-server) — Manage Sanity CMS content and schemas from an agent. · area: databases-orms
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) — Pulls browser performance data and client errors into an agent. · area: observability
- [Microsoft Clarity](https://clarity.microsoft.com/) — Session recording and heatmap analytics whose exports were analysed by the agent. · area: observability

## Worth learning next

- Building an internal MCP server so non-engineers can query your backend systems safely (scoping, auth, read-only tools).
- Managing context hygiene in agents: what to load as canonical context versus keep out.

## Source

- Issue on the web: https://www.news.aakashg.com/p/mike-bal-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c254357752270c)
