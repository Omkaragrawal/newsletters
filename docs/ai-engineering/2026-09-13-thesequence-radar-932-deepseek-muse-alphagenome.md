---
title: "The Sequence Radar - Issue 932: Last Week in AI: DeepSeek V4.1-Flash, AlphaGenome Atlas, Meta Muse, and OpenAI's Proposed Math Breakthrough"
source: "TheSequence"
date: 2026-09-13
topic: ai-engineering
tags: [ai-news, deepseek, agents, mixture-of-experts, digest]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-932-last"
gmail_thread: "1a09a78f835a238a"
---

## Summary

The weekly radar frames four releases as different ways of turning compute into useful work: DeepSeek's cheaper and faster V4.1-Flash, DeepMind's precomputed AlphaGenome Atlas of about nine billion genetic variants, Meta's Muse personal agent running in its own VM, and OpenAI's claimed Navier-Stokes result from roughly 10,000 coordinated agents. It also summarises five research papers, four tech releases (including OpenAI's managed Agents API) and a round of AI funding news.

## Key takeaways

- Cheaper inference changes agent design budgets: each screen-inspect, act, check and retry step costs tokens, so faster mid-size models make longer feedback loops affordable.
- A useful personal agent is a whole system (model, memory, a dedicated computer, permissions, execution history), and Meta pairs Muse with a separate Sentinel agent that checks outbound actions plus user approval for sensitive ones.
- OpenAI's Agents API is a managed Codex harness for durable cloud agents: sessions, orchestration, context compaction, recovery, MCP tools and parallel subagents, hosted or self-hosted.
- DeepSeek-V4.1-Flash is described as a 552B MoE with an asymmetric encoder-decoder (8B active on input, 16B on output) and a much smaller KV cache.
- Research picks include Procedural Graphs (editable what-to-do graphs that guide ReAct agents), NVIDIA's online draft co-training for speculative decoding during RL (up to about 1.88x), and a finding that models detect unanswerable questions but that signal is nearly orthogonal to refusal.

## Links

- [The Sequence Radar - Issue 932](https://thesequence.substack.com/p/the-sequence-radar-issue-932-last) — The issue itself: editorial, research summaries, releases and news. The linked papers and announcements were tracking links that could not be resolved, so they are omitted. (not read: from issue text)

## Packages and tools

- [OpenAI Agents API](https://openai.com/) — Managed harness for durable cloud agents with sessions, compaction, recovery, MCP and subagents. · area: ai-llm
- [DeepSeek](https://www.deepseek.com/) — V4.1-Flash, a 552B mixture-of-experts model with native multimodal input, now default on the API. · area: ai-llm

## Worth learning next

- Durable agent execution: checkpointing, recovery and compaction for long-running agents
- Permission gating and outbound-action review for agents that act on a user's accounts
- Speculative decoding basics (draft and verify) behind faster inference

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-932-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a09a78f835a238a)
