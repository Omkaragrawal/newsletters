---
title: "context maxxxingg"
source: "Staying Ahead"
date: 2026-05-11
topic: llm-usage
tags: [claude-code, context-window, prompt-caching, llm-cost, context-management, mcp]
link: "https://newsletter.stayingahead.com/p/save-your-tokens"
gmail_thread: "19e171e81bc0ab9b"
---

## Summary

Vaibhav Sisinty spent two weeks loading everything into Claude Code's 1M-token context (GA in March at standard rates) and found costs rose with no gain in output. This issue explains why: every turn re-sends the whole conversation, output tokens cost five times input, and prompt caching only works on a stable prefix. It works through the numbers for a 30-turn session and ends with four session habits plus when the big window is genuinely the right tool.

## Key takeaways

- Every Claude Code turn re-sends system prompt, `CLAUDE.md`, tool definitions and all prior turns; at 200K tokens compaction used to fire around turns 50 to 80, while 1M lets long multi-file tasks finish without a lossy summary.
- Prompt caching is a prefix match with a 90% discount on cached input; anything dynamic near the top (a timestamp, session ID) invalidates the cache for the whole session. Custom harnesses on the raw API must set `cache_control` themselves.
- Worked example at turn 30: about 124,500 input tokens per request, of which 44,500 are stable and cacheable; caching brings total cost to about $0.61 per turn versus $0.73, roughly 16% cheaper per session.
- Output dominates the bill on Sonnet 4.6 ($3 input / $15 output per million); extended thinking can add 30K to 40K output-billed tokens per request, so lower the effort level for simple tasks.
- Keep `CLAUDE.md` under about 200 lines and move specialised workflows into on-demand Skills; `/clear` between unrelated tasks, or `/compact` with explicit keep and drop instructions.
- Audit with `/context` and disable unused MCP servers via `/mcp`: five or more servers with 15 tools each can eat 50K to 75K tokens before your first message, so about three is a practical ceiling.
- Compaction itself breaks the cache because the summary call uses a different system prompt; running it with the same prefix as the main agent keeps savings.

## Links

- [1M context is now generally available](https://claude.com/blog/1m-context-ga) — Anthropic's announcement that the 1M-token window is GA for Claude Code with no premium. (not read: fetch limit)
- [Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows) — How context accumulates across turns and how compaction works. (not read: fetch limit)
- [Claude Sonnet pricing](https://www.anthropic.com/claude/sonnet) — Model page with per-million-token input and output prices. (not read: fetch limit)
- [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing) — Pricing reference including the cached-input discount. (not read: fetch limit)
- [Best MCP servers (Toolradar guide)](https://toolradar.com/guides/best-mcp-servers) — Guide that measured how much context loaded MCP tool definitions consume. (not read: fetch limit)

## Packages and tools

- [Amp](https://ampcode.com/) — Sourcegraph's model-agnostic coding agent with a free ad-supported tier; can switch models mid-session. · area: ai-llm
- [Context7](https://github.com/upstash/context7) — MCP server that injects current, version-specific library docs into the agent's context to stop hallucinated APIs. · area: ai-llm
- [Git Pitcher](https://gitpitcher.com/) — Turns a repo into structured plans and prompt packs for downstream agents. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; `/context`, `/clear`, `/compact` and `/mcp` commands covered. · area: ai-llm

## Worth learning next

- Structure your own LLM calls (for example in a Node.js service) with a stable cached prefix and measure cache hit rate as a metric.
- Move rarely used `CLAUDE.md` sections into Skills and check the before and after with `/context`.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/save-your-tokens
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e171e81bc0ab9b)
