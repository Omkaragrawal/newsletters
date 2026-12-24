---
title: "Prompt Caching in LLMs!"
source: "Daily Dose of Data Science"
date: 2026-03-10
topic: ai-engineering
tags: [prompt-caching, kv-cache, agent-costs, claude-code, llm-inference]
link: "https://blog.dailydoseofds.com/p/prompt-caching-in-llms"
gmail_thread: "19cd479a8e10a7ce"
---

## Summary

Explains prompt caching for agents, using Claude Code as the worked example. Every agent turn resends the system prompt, tool definitions and project context; caching stores the KV tensors of that unchanging prefix, keyed by a hash of the token sequence, so later requests skip its prefill. The post walks through the pricing, a 30-minute Claude Code session that hits a 92% cache rate, the ways caches break in production, and how to lay out your own agent's prompt so the cache stays hot.

## Key takeaways

- Order every request as a stable prefix then a growing suffix: system rules, then all tool definitions, then retrieved reference context, then conversation history and tool outputs at the bottom.
- The cache is an exact hash of the token sequence from the start, so any change upstream (a timestamp in the system prompt, tool schema keys serialized in a different order, a tool's parameters changed mid-session) is a full miss.
- Anthropic pricing: cache reads 0.1x base input, writes 1.25x, one-hour cache 2.0x; a 20,000-token prefix over 50 turns is 1M tokens you otherwise pay for at full price.
- Claude Code example: about 2M tokens in a session, 1.84M served from cache, cost about $1.15 instead of $6.00 (81% less); it never mutates the prefix and instead appends state updates as reminder tags in the next user message.
- Don't add or remove tools or switch models mid-session (caches are per model); for compaction, fork with the same prefix and append the compaction instruction as a new message.
- Monitor `cache_creation_input_tokens`, `cache_read_input_tokens` and `input_tokens`; cache efficiency = reads / (reads + writes), tracked like uptime.

## Packages and tools

- [@anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Terminal coding agent designed around keeping the prompt cache hot (subagents pass summaries, `/cost` shows cache use). · area: ai-llm
- [@anthropic-ai/sdk](https://www.npmjs.com/package/@anthropic-ai/sdk) — Anthropic API client; supports cache breakpoints and automatic prompt caching with usage fields for cache reads and writes. · area: ai-llm

## Worth learning next

- Audit a Node.js LLM service for cache breakers: timestamps or request ids in system prompts, non-deterministic JSON key order in tool schemas.
- Add cache-efficiency metrics from API usage fields to your observability dashboards.
- Compare provider-side prefix caching with semantic caching of whole responses and when each fits.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/prompt-caching-in-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd479a8e10a7ce)
