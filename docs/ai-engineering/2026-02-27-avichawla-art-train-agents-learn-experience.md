---
title: "ART: Train Agents That Can Learn From Experience"
source: "Daily Dose of Data Science"
date: 2026-02-27
topic: ai-engineering
tags: [grpo, reinforcement-learning, agents, llm-as-judge, mcp, text-to-sql]
link: "https://blog.dailydoseofds.com/p/art-train-agents-that-can-learn-from"
gmail_thread: "19c9b4beeba7b29c"
---

## Summary

Avi Chawla explains why supervised fine-tuning teaches a model what to say but not how to succeed at multi-step tasks, and how reinforcement fine-tuning with GRPO fills that gap. He then walks through OpenPipe's open-source ART (Agent Reinforcement Trainer): a client that records each agent run as a trajectory and a GPU backend with vLLM inference plus an Unsloth GRPO trainer that hot-loads new LoRA checkpoints. RULER, ART's LLM-as-judge reward, ranks trajectories so you need no hand-written reward function. The hands-on part trains a Qwen2.5-3B text-to-SQL agent against a local FastMCP database server.

## Key takeaways

- GRPO samples N completions per prompt (e.g. 4), scores them, and pushes the model toward above-average ones; only the relative order within the group matters, not the absolute scores.
- Relative judging is more reliable than absolute: asking an LLM "which of these 4 attempts best met the goal?" is steadier than "rate this 0 to 10", and fits GRPO because it normalises rewards per group anyway.
- OpenPipe's ART-E email-search agent (Qwen2.5-14B) reached 96% accuracy, beat o3, o4-mini, Gemini 2.5 Pro and GPT-4.1, ran 5x faster than o3 (1.1 s vs 5.6 s) and 64x cheaper (0.85 vs 55.19 per 1,000 runs), trained on one GPU for under $80.
- RL pays off when the agent must chain 4 to 6 dependent tool calls; for single-tool lookups a plain prompt is enough.
- Training scenarios can be generated from tool schemas alone (single lookups, multi-table JOINs, edge cases), so no labelled data is needed.
- The trained SQL agent learns behaviours like "inspect the schema before querying" through practice, not instructions, and finishes in fewer turns.

## Links

- [ART on GitHub](https://github.com/OpenPipe/ART) — The open-source Agent Reinforcement Trainer repo: GRPO training for multi-turn, tool-using agents, with RULER rewards and integrations for LangGraph, CrewAI and ADK. (not read: fetch limit)

## Packages and tools

- [ART](https://github.com/OpenPipe/ART) — OpenPipe's open-source framework for GRPO reinforcement training of agents in any Python app; supports Qwen 2.5/3, Llama and most vLLM models. · area: ai-llm
- [RULER](https://github.com/OpenPipe/ART) — ART's LLM-as-judge reward function that scores groups of trajectories from 0 to 1 without labelled data. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference server, used as ART's inference backend. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fast, memory-efficient fine-tuning library powering ART's GRPO trainer. · area: ai-llm
- [FastMCP](https://github.com/jlowin/fastmcp) — Python framework for building MCP servers; used for the local database tool server. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent orchestration framework ART integrates with. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework ART integrates with. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's agent framework, also supported by ART. · area: ai-llm

## Worth learning next

- How GRPO differs from PPO (no value model, group-relative advantages) and why it became the default for reasoning and agent RL.
- Using pairwise or group LLM-as-judge ranking for evals of a production agent, not only for training.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/art-train-agents-that-can-learn-from
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9b4beeba7b29c)
