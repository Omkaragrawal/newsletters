---
title: "How I AI: Fable 5.2 Review + How I fight token fraud as a solo founder + Building a Claude Code family OS"
source: "Lenny's Newsletter (How I AI)"
date: 2026-11-16
topic: llm-usage
tags: [claude-code, context-management, abuse-prevention, mcp, model-evaluation]
link: "https://www.lennysnewsletter.com/p/how-i-ai-fable-52-review-how-i-fight"
---

## Summary

A weekly roundup of three How I AI podcast episodes. One shows a Claude Code + Obsidian setup that keeps durable context in inspectable Markdown files instead of long chats. Another covers how an AI SaaS lost tens of thousands of dollars to token fraud and the defences built against it. The third is a hands-on review of a new Claude model across creative and engineering tasks.

## Key takeaways

- Persistent Markdown memory beats long chats because context can be inspected, corrected and reused; a custom linter stops agents bloating shared files.
- Ask the agent what context it needs before feeding it data; start fresh or inspect its reasoning when it drifts, before bad facts reach memory files.
- Token fraud patterns in AI products: farmed free trials, resold promo codes, card testing, product relays, and custom MCP connections abused as a 24/7 compute worker.
- Defences: drop free trials and promo codes, allow-list MCP hosts and block free tunnels, geo-blocking at the edge, track spend in dollars not requests, and classify suspicious sessions with a cheap model, then ban or silently downgrade to a cheaper model.
- Give AI support agents hard rules so they cannot restore banned accounts or hand out promo codes.
- Reviewer's model split: one model as default for most coding, a newer model for larger-scope or more creative tasks, and strong design direction needed for UI work.

## Worth learning next

- Per-user cost metering and rate limiting for LLM endpoints in a Node.js API.
- Abuse detection on AI routes (bot detection, anomaly thresholds, kill switches).
- Structuring CLAUDE.md and memory files so agent context stays small and accurate.
