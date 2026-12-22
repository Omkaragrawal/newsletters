---
title: "How to Fine-Tune LLMs in 2026"
source: "Daily Dose of Data Science"
date: 2026-09-17
topic: ai-engineering
tags: [fine-tuning, grpo, reinforcement-learning, llm-as-judge, kv-cache]
link: "https://blog.dailydoseofds.com/p/how-to-fine-tune-llms-in-2026-bf8"
gmail_thread: "1a0abf42d02ec1b9"
---

## Summary

The issue argues that a small open model fine-tuned on one task can beat a much larger general model at lower cost and latency, and that reinforcement fine-tuning no longer needs labelled data or hand-written rewards. It explains supervised versus reinforcement fine-tuning, how GRPO scores a group of completions relative to each other, the open-source ART trainer for multi-step tool-using agents, and RULER, which uses an LLM judge to rank trajectories as rewards. Two shorter items cover a shared team space for personal AI assistants and grouped-query attention as an 8x KV-cache reduction.

## Key takeaways

- Supervised fine-tuning teaches a model what to say by imitation; reinforcement fine-tuning teaches it how to succeed through trial, error and a reward, which suits agents that search, call APIs and reason over many steps.
- GRPO samples N completions per prompt, scores them, normalises each against the group average and reinforces the above-average ones; only the ordering matters, not the absolute scores, and no separate reward model is trained.
- ART splits into a client (your agent code, recording each run as a trajectory) and a backend (vLLM for inference, Unsloth-based GRPO training), loading a new LoRA checkpoint into the inference server after each step.
- RULER replaces hand-built reward functions with an LLM judge comparing several trajectories ("which of these four best met the goal?"), which is more consistent than asking for an absolute 0-10 rating.
- Grouped-query attention shares one KV head per group of query heads (8 query heads per KV head in Llama 3 70B), shrinking that part of the KV cache and decode-time KV reads 8x; it is an architecture choice, not a serving flag.

## Links

- [How to Fine-Tune LLMs in 2026](https://blog.dailydoseofds.com/p/how-to-fine-tune-llms-in-2026-bf8) — The issue on the web with the GRPO, ART and RULER walkthrough and a notebook that trains a 3B model to use any MCP server. (not read: from issue text)
- [Rowboat on GitHub](https://github.com/rowboatlabs/rowboat) — Open-source shared spaces where each team member brings their own assistant into a channel and specs are versioned back to the messages that changed them. (not read: from issue text)

## Packages and tools

- [ART (Agent Reinforcement Trainer)](https://github.com/OpenPipe/ART) — Open-source GRPO training for multi-turn, tool-calling agents, with LangGraph, CrewAI and ADK integrations. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Inference engine used by ART's backend. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fast LoRA fine-tuning library powering ART's GRPO training. · area: ai-llm
- [Rowboat](https://github.com/rowboatlabs/rowboat) — Shared team channels for personal AI assistants. · area: ai-llm

## Worth learning next

- LoRA adapters and serving several adapters on one base model
- Designing reward signals and judge prompts for agent tasks
- Attention variants (MHA, MQA, GQA, MLA) and their KV-cache cost

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-fine-tune-llms-in-2026-bf8
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0abf42d02ec1b9)
