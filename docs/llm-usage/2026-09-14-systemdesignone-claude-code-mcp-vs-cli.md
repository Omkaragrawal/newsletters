---
title: "You're Probably Using Claude Code Wrong"
source: "System Design One (Neo Kim)"
date: 2026-09-14
topic: llm-usage
tags: [claude-code, mcp, cli, browser-automation, prompt-injection]
link: "https://newsletter.systemdesign.one/p/claude-code-mcp-vs-cli"
gmail_thread: "1a09fb678e742a11"
---

## Summary

Part 2 of a guest series on Claude Code covers the four ways it can reach beyond your local machine: MCP servers, CLIs, plugins and slash commands. The free part shows installing an MCP connector (a web scraper) to rebuild a landing page from a scraped site, then using an unofficial NotebookLM CLI from the terminal with browser-based authentication. Browser automation, plugins and slash commands are in the paid part (free preview only).

## Key takeaways

- MCP connects the agent to external apps and data, but untrusted MCP servers and scraped web content can both carry prompt injection; install only trusted servers and keep manual approval on.
- A CLI can beat MCP when setup is simpler, token usage is lower and reliability matters; Claude Code lives in the terminal, so wiring a tool through its CLI is often the faster path, including for tools with no official integration.
- Browser-based auth for a CLI typically stores session credentials in a local JSON file that later runs reuse, which is convenient but is a secret to protect.
- A dedicated scraper returns the full page structure, which gives much better input for "rebuild something like this" tasks than a plain web search.

## Links

- [You're Probably Using Claude Code Wrong](https://newsletter.systemdesign.one/p/claude-code-mcp-vs-cli) — The full post on MCP vs CLI vs plugins vs slash commands, with the browser automation section for paid readers. (not read: from issue text)
- [notebooklm-py](https://github.com/teng-lin/notebooklm-py) — Unofficial NotebookLM command-line tool the author installs and drives from Claude Code to generate an infographic. (not read: from issue text)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Terminal coding agent; the post covers its MCP, CLI, plugin and slash-command integration points. · area: ai-llm
- [Firecrawl](https://www.firecrawl.dev/) — Web scraping and crawling service used as an MCP connector to extract a whole page's structure. · area: ai-llm
- [notebooklm-py](https://github.com/teng-lin/notebooklm-py) — Unofficial CLI for Google NotebookLM. · area: cli-terminal

## Worth learning next

- Prompt-injection defences when agents read untrusted MCP output or web pages
- Writing a small CLI that an agent can call instead of an MCP server, and comparing token cost
- Claude Code permission modes and hooks for approving tool calls

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/claude-code-mcp-vs-cli
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a09fb678e742a11)
