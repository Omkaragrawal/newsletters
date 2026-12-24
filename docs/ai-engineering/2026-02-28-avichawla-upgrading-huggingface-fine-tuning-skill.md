---
title: "Upgrading the HuggingFace Fine-Tuning Skill"
source: "Daily Dose of Data Science"
date: 2026-02-28
topic: ai-engineering
tags: [fine-tuning, agent-skills, mcp, coding-agents, context-engineering]
link: "https://blog.dailydoseofds.com/p/upgrading-the-huggingface-fine-tuning"
gmail_thread: "19ca06a522b43cd7"
---

## Summary

Hugging Face published a skill that lets Claude Code or another coding agent fine-tune open-source LLMs from a plain-English request: it picks a GPU, submits the training job, watches it and pushes the model to the Hub. Its gap is that it expects a clean dataset already on the Hub, so the authors bolted Bright Data's Web MCP server onto it, letting the agent scrape Reddit, YouTube, Amazon and similar sites, shape the results into instruction-response pairs, validate them and then hand off to the existing training flow. The second half of the issue gives a mental model of the six kinds of context an agent needs: instructions, examples, knowledge, memory, tools and tool results.

## Key takeaways

- An agent skill can own the full fine-tuning loop (dataset validation, GPU choice, training script, job submission, monitoring, push to Hub); the hard part left for you is getting good training data.
- Compose skills with MCP servers: the training skill stays untouched and a scraping MCP adds the missing data-collection step, so one prompt like "scrape 500 Python threads, turn them into instruction-response pairs, SFT Qwen3-0.6B" runs end to end.
- Six context layers for agents: instructions (who, why, how), examples (good and bad behaviour), knowledge (domain, APIs, data models), memory (short- and long-term), tools (with parameters and examples) and tool results fed back for self-correction.
- A weaker model with complete context often beats a frontier model with gaps; treat context as a designed system, not a line in the prompt.
- Scraped data still needs a validation step before training; garbage in the dataset becomes behaviour in the model.

## Links

- [We Got Claude to Fine-Tune an Open Source LLM (Hugging Face blog)](https://huggingface.co/blog/hf-skills-training) — Introduces the `hf-llm-trainer` skill: a coding agent validates the dataset, picks a GPU, writes and submits the training script to Hugging Face cloud GPUs, tracks progress and pushes the model to the Hub; needs a paid Hugging Face plan and a write token.
- [Bright Data MCP server (GitHub)](https://github.com/brightdata/brightdata-mcp) — MCP server that gives agents web search, scraping and browser automation with CAPTCHA and IP-block handling; the issue says it covers 60+ tools across 40+ platforms. (not read: fetch limit)
- [Hugging Face Skills (GitHub)](https://github.com/huggingface/skills) — Repo holding Hugging Face's agent skills, including the trainer skill that the issue extends. (not read: fetch limit)
- [AI Agent Crash Course, Part 1](https://blog.dailydoseofds.com/p/ai-agent-crash-coursepart-1) — First part of the authors' 17-part agents course: fundamentals of autonomous agents, later parts cover tools, CrewAI Flows, memory types, ReAct/planning/multi-agent patterns from scratch and memory optimisation. (not read: fetch limit)
- [10 Practical Steps to Improve Agentic Systems](https://blog.dailydoseofds.com/p/10-practical-steps-to-improve-agentic) — Parts 13-14 of the course, on practical ways to make agent systems more reliable. (not read: fetch limit)
- The issue's own GitHub repo with run instructions was a tracking redirect that could not be resolved. (not read: failed)

## Packages and tools

- [@brightdata/mcp](https://www.npmjs.com/package/@brightdata/mcp) — Bright Data's Web MCP server for agent web access, scraping and anti-bot handling. · area: ai-llm
- [Hugging Face Skills](https://github.com/huggingface/skills) — Agent skills from Hugging Face; `hf-llm-trainer` runs fine-tuning jobs on HF cloud GPUs from a coding agent. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used here to drive the skill. · area: ai-llm
- [Qwen3](https://github.com/QwenLM/Qwen3) — Open model family; the 0.6B model is the example fine-tuning target. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework (Crews and Flows) used throughout the crash course. · area: ai-llm

## Worth learning next

- Supervised fine-tuning basics (SFT, LoRA) and when fine-tuning beats RAG or better prompting.
- Writing your own agent skill for a repetitive backend task, and wiring it to an MCP server.
- Designing an agent's memory layer: what goes in short-term context versus a long-term store.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/upgrading-the-huggingface-fine-tuning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca06a522b43cd7)
