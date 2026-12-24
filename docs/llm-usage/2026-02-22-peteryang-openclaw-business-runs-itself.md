---
title: "Full Tutorial: Use OpenClaw to Build a Business That Runs Itself | Nat Eliason"
source: "Behind the Craft (Peter Yang)"
date: 2026-02-22
topic: llm-usage
tags: [openclaw, agent-memory, ai-agents, prompt-injection, automation]
link: "https://creatoreconomy.so/p/use-openclaw-to-build-a-business-that-runs-itself-nat-eliason"
gmail_thread: "19c85c431b378a7b"
---

## Summary

Podcast episode with Nat Eliason, who gave his OpenClaw bot "Felix" $1,000 to start its own business and says it made about $14,700 in three weeks through a website, an info product and an X account. The episode covers running several OpenClaw chats in parallel on different projects, how the bot resists prompt injections from X, heartbeat and cron jobs, delegating coding to Codex, and a three-layer memory system. The email shows the chapter list and the first takeaway; the rest, including Nat's long memory-setup prompt, is behind the paywall.

## Key takeaways

- Set up memory before anything else, so every conversation from day one feeds a durable store: the guest calls this the biggest unlock.
- Layer 1 is a knowledge graph of durable facts in a PARA folder (projects, areas, resources, archives) with summary files for quick lookup.
- Layer 2 is a dated daily-notes file the bot writes during conversations; a nightly consolidation job moves important facts into layer 1.
- Layer 3 is tacit knowledge about the owner: communication preferences, workflow habits, hard rules and lessons from past mistakes.
- An always-on agent needs scheduled triggers (heartbeat, cron) and delegation to a coding agent, plus explicit defences against prompt injection from the public content it reads.

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source, always-on personal AI agent that runs chats, cron jobs and tools. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used here as the bot's delegate for code. · area: ai-llm

## Worth learning next

- Designing a memory layer for an agent backend in Node.js: append-only daily logs plus a nightly job that consolidates facts into a structured store.
- Prompt-injection defences for agents that read untrusted content (separating instructions from data, tool permission limits).

## Source

- Issue on the web: https://creatoreconomy.so/p/use-openclaw-to-build-a-business-that-runs-itself-nat-eliason
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c85c431b378a7b)
