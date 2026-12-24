---
title: "How This Non-Technical Founder Used AI Agents to Become an Open Source Legend | Matt Van Horn"
source: "Behind the Craft"
date: 2026-06-14
topic: llm-usage
tags: [coding-agents, compound-engineering, agent-skills, cli-tools, mcp, open-source]
link: "https://creatoreconomy.so/p/the-ai-agent-system-behind-this-non-technical-founder-matt-van-horn"
gmail_thread: "19ec67bff7ec842e"
---

## Summary

Peter Yang interviews Matt Van Horn, who has no CS degree and doesn't read code or the plans his agents write, yet built last30days (a #1 trending GitHub repo with 44K+ stars) and Printing Press, which turns any website or app into a CLI an agent can drive. They cover his Compound Engineering loop, how Printing Press discovers hidden APIs, why a CLI plus a skill beats MCP for agent workflows, and how he contributes to big Python and Go repos. The email's top-10 takeaways are cut off after the second one.

## Key takeaways

- Structured skills beat ad-hoc prompting: Compound Engineering splits work into `/ce-brainstorm` (requirements doc), `/ce-plan` (research codebase, edge cases, path), `/ce-work` (execute following project patterns) and `/lfg` (plan through to PR in one run).
- Printing Press generates an agent-usable CLI for a site by reading its docs, finding niche GitHub projects and sniffing the site's hidden API calls, so agents can use services that have no official API.
- He argues a CLI plus a skill file is a better agent interface than an MCP server: agents already know how to call commands, and the skill explains when and how.
- A non-coder can ship real open source if the loop forces planning, pattern-following and review before code lands, rather than one-shot generation.

## Links

- [Episode page](https://creatoreconomy.so/p/the-ai-agent-system-behind-this-non-technical-founder-matt-van-horn) — Full episode with timestamps and the complete top-10 takeaways list. (not read: fetch limit)

## Packages and tools

- [last30days-skill](https://github.com/mvanhorn/last30days-skill) — Agent skill that researches what was said about a topic across platforms in the last 30 days and synthesises grounded findings · area: ai-llm
- [cli-printing-press](https://github.com/mvanhorn/cli-printing-press) — Generates agent-native CLIs for websites and APIs by researching docs, repos and hidden API requests · area: ai-llm
- [compound-engineering-plugin](https://github.com/everyinc/compound-engineering-plugin) — Every's set of coding-agent skills (brainstorm, plan, work, review, full-loop) for Claude Code and Codex · area: ai-llm
- [Riverside](https://riverside.fm) — Podcast recording and editing tool the host uses · area: utilities

## Worth learning next

- Try a plan, work, review skill loop on one backend ticket and compare its PR with your usual prompting.
- Weigh CLI-plus-skill against MCP for an internal tool you'd expose to agents: discoverability, auth, and how errors surface.

## Source

- Issue on the web: https://creatoreconomy.so/p/the-ai-agent-system-behind-this-non-technical-founder-matt-van-horn
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ec67bff7ec842e)
