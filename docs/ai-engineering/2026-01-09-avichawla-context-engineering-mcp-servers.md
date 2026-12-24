---
title: "Context Engineering for MCP Servers"
source: "Daily Dose of Data Science"
date: 2026-01-09
topic: ai-engineering
tags: [mcp, context-engineering, token-optimization, tool-calling, web-scraping]
link: "https://blog.dailydoseofds.com/p/context-engineering-for-mcp-servers"
gmail_thread: "19b9f8f3a5f4c4be"
---

## Summary

When an MCP client connects, it loads every tool definition into the model's context; a 60-tool server can cost about 10k tokens before any work and distracts the model into picking wrong tools or inventing parameters. Using the open-source Bright Data MCP server as the example, the post shows three fixes: load only a tool group, hand-pick individual tools, and shrink tool outputs by stripping markdown. It is partly a sponsored product demo, but the pattern applies to any MCP server you build.

## Key takeaways

- Tool definitions are a fixed per-request cost: 60+ tools is roughly 10k tokens, paid on every turn, and irrelevant tools lower tool-choice accuracy.
- Scope the server: expose tool groups (e-commerce, social, business, research, finance, app stores, browser, advanced scraping) and let the client config pick one; the server builds the tool list dynamically, cutting tool-context tokens by 78-95%.
- For narrow agents, allow-list individual tools (a price monitor needs two tools, not thirty); groups and individual picks can be combined.
- Optimise outputs too: run scraped markdown through remark + strip-markdown to drop links, image syntax, heading and emphasis markup while keeping the text, about 40% fewer tokens per scraped page.
- Design rule for your own MCP servers: make tool exposure configurable per client, and return the leanest representation the model needs.

## Links

- [Bright Data MCP server](https://github.com/brightdata/brightdata-mcp) — Open-source MCP server with 32 tools for web search, scraping (1,200+ pre-built scrapers for structured data), browser automation and collecting ChatGPT/Perplexity answers; a `GROUPS` setting loads bundles (for example `scrapers`, `browser`, `geo`, `advanced_scraping`) and a `TOOLS` setting picks individual tools, otherwise all 32 load. Free tier is 5,000 requests a month.
- [Code execution with MCP (Anthropic)](https://www.anthropic.com/engineering/code-execution-with-mcp) — The Anthropic article the issue refers to: present MCP servers as code APIs so the agent loads only the tool definitions it needs and filters data in a sandbox before it reaches the model; a Drive-to-Salesforce example drops from about 150,000 to 2,000 tokens (98.7% less) and avoids passing a 50k-token transcript through the model twice.

## Packages and tools

- [Bright Data MCP](https://github.com/brightdata/brightdata-mcp) — Web-data MCP server; now supports tool groups, hand-picked tools and markdown stripping of outputs. · area: ai-llm
- [remark](https://www.npmjs.com/package/remark) — Markdown processor used by the server to transform scraped pages. · area: utilities
- [strip-markdown](https://www.npmjs.com/package/strip-markdown) — remark plugin that removes markdown formatting while keeping text, used for ~40% token savings. · area: utilities
- [Claude Desktop](https://claude.ai/download) — MCP client used in the demo configurations. · area: ai-llm
- [Cursor](https://cursor.com/) — Named as another MCP client that loads all tool definitions on connect. · area: ai-llm

## Worth learning next

- Building a Node.js MCP server with the official TypeScript SDK and making its tool list configurable per client.
- Measuring tool-definition tokens per request and trimming tool descriptions and schemas.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/context-engineering-for-mcp-servers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9f8f3a5f4c4be)
