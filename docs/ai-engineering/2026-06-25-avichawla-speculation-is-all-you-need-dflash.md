---
title: "Speculation Is All You Need!"
source: "Daily Dose of Data Science"
date: 2026-06-25
topic: ai-engineering
tags: [speculative-decoding, inference-optimization, llm-inference, reinforcement-learning, grpo]
link: "https://blog.dailydoseofds.com/p/speculation-is-all-you-need"
gmail_thread: "19efbae68470967f"
---

## Summary

The issue explains speculative decoding and why its speed-up usually stalls at 2-3x: the small draft model still generates one token at a time. Modal's new DFlash drafters for Qwen models replace the autoregressive drafter with a block-diffusion model that proposes a whole block in one parallel pass and conditions on hidden states from several layers of the target model, which lifted acceptance length from about 3 to over 9. A second section introduces ART (Agent Reinforcement Trainer), an open-source framework that trains multi-turn, tool-using agents with GRPO and an LLM judge instead of hand-written rewards.

## Key takeaways

- Speculative decoding speed-up tracks acceptance length almost linearly because decode is memory-bound: reading tens of GB of weights per step costs the same whether the pass verifies one token or a block, so each accepted token is nearly free.
- Benchmarks on Qwen 3.5 27B on one B200: acceptance length 2 gave 1.86x, 4 gave 3.57x, 8 gave 5.62x; Qwen 3.5 122B-A10B with a tuned drafter went from about 250 to over 1000 tokens/sec at concurrency 1.
- Output stays identical to normal decoding: the target keeps tokens up to the first mismatch, replaces that one with its own prediction and discards the rest.
- Draft length is a trade-off: too short barely helps, too long wastes compute on tokens thrown away after the first miss.
- Training the drafter on the target's own outputs and on real production traffic is the practical way to raise acceptance length; DFlash drafters already work with vLLM, SGLang and Transformers.
- ART follows the GRPO idea: let the agent try a task several times, have an LLM judge rank the attempts relative to each other, and learn from the better ones, with no manual reward function.

## Links

- [Speculative Decoding in LLMs](https://blog.dailydoseofds.com/p/speculative-decoding-in-llms) — The newsletter's longer breakdown of drafting, verification, rejection sampling and other speed-up techniques. (not read: fetch limit)
- [DFlash draft models on Hugging Face (e.g. Qwen3.5-9B-DFlash)](https://huggingface.co/modal-labs/Qwen3.5-9B-DFlash) — Modal's published block-diffusion drafters for Qwen and other model families. (not read: fetch limit)
- [ART (Agent Reinforcement Trainer)](https://github.com/OpenPipe/ART) — Open-source repo with the notebook from the video, fine-tuning Qwen to search emails with GRPO. (not read: fetch limit)

## Packages and tools

- [DFlash drafters](https://huggingface.co/modal-labs/Qwen3.5-9B-DFlash) — Block-diffusion draft models for speculative decoding, trained on target outputs and production traffic. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine; supports DFlash drafters and serves rollouts for ART. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework with DFlash support. · area: ai-llm
- [Transformers](https://github.com/huggingface/transformers) — Hugging Face model library, integrated with DFlash. · area: ai-llm
- [ART](https://github.com/OpenPipe/ART) — RL framework for multi-turn, tool-calling agents with GRPO and LLM-judge rewards; integrates with LangGraph, CrewAI and ADK. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fine-tuning library ART uses to apply GRPO training. · area: ai-llm

## Worth learning next

- Why LLM decode is memory-bandwidth bound, and what that means for batching and throughput when you self-host a model behind a Node.js API.
- GRPO basics and when RL fine-tuning a small model beats prompting a large one for a narrow agent task.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/speculation-is-all-you-need
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19efbae68470967f)
