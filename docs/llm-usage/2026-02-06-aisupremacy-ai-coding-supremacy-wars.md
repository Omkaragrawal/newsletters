---
title: "The AI Coding Supremacy wars"
source: "AI Supremacy"
date: 2026-02-06
topic: llm-usage
tags: [coding-agents, claude-code, codex, model-releases, ai-news]
link: "https://www.ai-supremacy.com/p/the-ai-coding-supremacy-wars-saaspocaplyse-vibe-working-era"
gmail_thread: "19c32841193d0ca3"
---

## Summary

A news-and-analysis issue on a busy week for AI coding: OpenAI's GPT-5.3-Codex and Frontier enterprise agent platform, Anthropic's Claude Opus 4.6 and Alibaba's Qwen3-Coder-Next, plus a watch list of expected launches (GLM-5, DeepSeek V4 and R2, Kimi K2.5's agent-swarm API, Gemini 3.5, Grok 5, Claude Sonnet 5, Qwen 3.5). It cites SemiAnalysis's estimate of Claude Code's share of public GitHub commits and points to guest writer Jeff Morhous's guides (Claude Code vs Cursor, using AI without skill atrophy, getting distinctive designs out of Claude Code). The free preview stops before the comparison of Opus 4.6 and GPT-5.3-Codex, the explanation of how Codex works, and the "SaaSpocalypse" and capex sections.

## Key takeaways

- SemiAnalysis estimated that about 4% of public GitHub commits were authored by Claude Code in early February 2026, and projected 20%+ of daily commits by the end of 2026 on the current trend.
- Benchmarks for coding models are getting harder to compare: Anthropic did not publish SWE-Bench Pro for Opus 4.6, so outside analysts lined models up on Terminal-Bench (Terminus 2) numbers instead.
- To understand how a coding agent works, read OpenAI's "Unrolling the Codex agent loop": the model is called repeatedly with tool results appended until it decides the task is done.
- The author expects AI-coding gains to spread into "vibe working" in other office jobs, naming financial services and banking staff as most exposed (opinion, not data).

## Links

- [Introducing GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/) — OpenAI's launch post for its newest Codex coding model. (not read: fetch limit)
- [Introducing Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) — Anthropic's launch post for Opus 4.6, released the same week and aimed at coding and agentic work. (not read: fetch limit)
- [Qwen3-Coder-Next](https://huggingface.co/Qwen/Qwen3-Coder-Next) — Alibaba's open-weight coding model built for coding agents and local development. (not read: fetch limit)
- [Introducing OpenAI Frontier](https://openai.com/index/introducing-openai-frontier/) — OpenAI's enterprise platform for building, deploying and managing AI agents as "coworkers". (not read: fetch limit)
- [Sebastian Raschka's benchmark comparison note](https://substack.com/@rasbt/note/c-210557532) — A side-by-side of Opus 4.6 and GPT-5.3-Codex on the coding-benchmark numbers that were available. (not read: fetch limit)
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop) — OpenAI's explanation of the loop behind the Codex agent, recommended in the issue as the best resource on how it works. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent, estimated at about 4% of public GitHub commits. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, now on GPT-5.3-Codex. · area: ai-llm
- [Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder) — Alibaba's open coding-model family, including Qwen3-Coder-Next. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor compared with Claude Code in a linked guide. · area: ai-llm

## Worth learning next

- Read the Codex agent-loop write-up and sketch the same loop in Node.js (call the model, run the tool, append the result, repeat) to see where context grows and where to cap it.
- Habits for using coding agents without losing skill: review and rewrite generated code by hand, and keep a few tasks agent-free.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/the-ai-coding-supremacy-wars-saaspocaplyse-vibe-working-era
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c32841193d0ca3)
