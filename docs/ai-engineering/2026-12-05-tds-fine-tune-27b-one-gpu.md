---
title: "Fine-tune 27B on one GPU"
source: "Towards Data Science"
date: 2026-12-05
topic: ai-engineering
tags: [qlora, fine-tuning, agent-memory, llm-observability, digest]
link: ""
gmail_thread: "1a24349aab36d299"
---

## Summary

The TDS daily for December 4. The lead shows QLoRA fine-tuning a 27B Qwen model on a single RTX 4090 to double the share of generated Blender scripts that run. Other picks compare trimming and summarisation for agent conversation memory, a PDF chatbot on Hugging Face ZeroGPU, the quantum computing stack, a job-market pipeline that asks Gemini for evidence, and a New Stack piece on why 200 OK says nothing about agent health.

## Key takeaways

- A 200 OK is not agent health: a well-formed but wrong refusal keeps dashboards green; monitor schema compliance, an evaluator-flagged false-block rate, refusal-rate shifts per prompt version, and downstream signals (escalations, users re-asking).
- QLoRA makes 27B tunable on 24 GiB: rank-16 adapters, gradient checkpointing and loss chunking vs ~332 GiB for a full BF16 fine-tune; 2,000 synthetic examples, 2 epochs, ~6 hours.
- Measure task success, not loss: held-out loss barely moved (0.370 → 0.365) while scripts that ran without errors went from 42 to 85 of 100.
- Trimming (keep the last N messages) is cheap and predictable but silently drops early facts; summarisation keeps them at the cost of an extra call and possible distortion; choose by conversation length and the cost of forgetting.

## Links

### Today's latest

- [QLoRA Fine-Tuning on One RTX 4090 Doubled Qwen's Working Blender Scripts](https://towardsdatascience.com/qlora-fine-tuning-on-one-rtx-4090-doubled-qwens-working-blender-scripts/) — Fine-tunes a 27B Qwen model with QLoRA on one consumer GPU using model-generated training scripts; runnable outputs on held-out prompts rose from 42 to 85.
- [Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/) — Tutorial for hosting a PDF Q&A bot on free shared GPUs (not read: from issue text).
- [AI Agent Memory Explained: Trimming vs. Summarization With the OpenAI API](https://towardsdatascience.com/ai-agent-memory-explained-trimming-vs-summarization-with-the-openai-api/) — Implements both strategies (last 3 messages vs summary plus last 4) and shows where each loses information.
- [The Quantum Computing Stack, Explained](https://towardsdatascience.com/the-quantum-computing-stack-explained/) — Layer-by-layer overview of quantum hardware and software (not read: from issue text).
- [A Job Market Pipeline That Asks Gemini for Proof (JobSignal)](https://towardsdatascience.com/a-job-market-pipeline-that-asks-gemini-for-proof-jobsignal/) — A data pipeline that requires the model to cite evidence for its extracted labels (not read: from issue text).

### Deep dives

- [Bayesian VECM for Long-Term Brand Effects, Explained and Stress-Tested](https://towardsdatascience.com/bayesian-vecm-for-long-term-brand-effects-explained-and-stress-tested/) — Repeat pick on Bayesian error-correction models for brand effects (not read: from issue text).
- [200 OK Is Dead as an AI Agent Health Signal. Here's What Comes Next.](https://thenewstack.io/silent-ai-agent-failures/) — Silent false refusals pass status-code monitoring; track output-quality and outcome signals instead.
- [3 Ways to Use Hermes for Your Workflow](https://aiweekender.insightmediagroup.io/3-ways-to-use-hermes-for-your-workflow) — Workflow ideas for the Hermes model or agent (not read: from issue text).

## Packages and tools

- [Gradio](https://www.gradio.app/) — Python UI library for ML demos, used for the PDF chatbot · area: ai-llm
- [Qwen](https://github.com/QwenLM) — Open model family fine-tuned in the lead article · area: ai-llm

## Worth learning next

- Agent observability beyond HTTP status: refusal rate and schema-validity metrics in a Node.js service.
- QLoRA basics (4-bit base weights, LoRA rank) for small domain fine-tunes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24349aab36d299)
