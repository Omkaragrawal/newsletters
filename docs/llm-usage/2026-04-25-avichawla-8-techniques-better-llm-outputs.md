---
title: "8 Techniques to Generate Better LLM Outputs"
source: "Daily Dose of Data Science"
date: 2026-04-25
topic: llm-usage
tags: [prompting, chain-of-thought, structured-output, llm-usage]
link: "https://blog.dailydoseofds.com/p/8-techniques-to-generate-better-llm"
gmail_thread: "19dc0c3187d7ec1f"
---

## Summary

A visual guide to eight prompting techniques, each matched to a failure mode of plain zero-shot prompting: few-shot examples, chain-of-thought, prompt hierarchy (system vs developer vs user), role prompts, negative prompting, JSON prompting, Attentive Reasoning Queries (ARQ) and Verbalized Sampling. For each it says how it works and when to reach for it, with the numbers behind the newer research techniques. The sponsor slot notes DeepSeek V4-Pro (1.6T-parameter MoE, 49B active, MIT licence, 1M context).

## Key takeaways

- Pick the technique by failure mode: inconsistent format → JSON prompting; shallow reasoning → CoT or ARQ; samey outputs → Verbalized Sampling; unwanted content → negative prompting; missing expertise → role prompting.
- ARQ replaces free-form "think step by step" with a fixed JSON checklist of domain questions answered before the reply; in 87 Parlant scenarios it reached 90.2% instruction adherence vs 86.1% for CoT and 81.5% for direct prompting.
- Verbalized Sampling ("give 5 responses with their probabilities") counters the mode collapse that RLHF/DPO cause; the paper reports 1.6-2.1x more diversity and is orthogonal to temperature.
- Put immutable rules in the system prompt: when levels conflict the model follows the higher level, so user input can't override core constraints.
- JSON prompting works with any model because the schema lives in the prompt (about 90%+ compliance on capable models); API-level structured outputs are stricter when available.
- Three to five few-shot examples are usually enough for format-heavy tasks like NL-to-SQL or custom classification.

## Links

- [8 prompting techniques (LLMOps crash course, part 1)](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — The issue's headline link points to the first part of the newsletter's LLMOps course, which frames how LLM apps are built and operated. (not read: fetch limit)
- [3 prompting techniques for reasoning in LLMs](https://www.dailydoseofds.com/p/3-prompting-techniques-for-reasoning-in-llms/) — Earlier deep dive on chain-of-thought, self-consistency and tree-of-thought prompting. (not read: fetch limit)
- [JSON prompting for LLMs](https://www.dailydoseofds.com/p/json-prompting-for-llms/) — Earlier post on defining an output schema inside the prompt to get parseable, consistent results. (not read: fetch limit)
- [ARQ: a new structured reasoning approach for LLMs](https://www.dailydoseofds.com/p/arq-a-new-structured-reasoning-approach-for-llms/) — Explains Attentive Reasoning Queries and why re-stating key rules at reasoning time improves adherence in multi-turn agents. (not read: fetch limit)
- [Verbalized sampling in LLMs](https://www.dailydoseofds.com/p/verbalized-sampling-in-llms/) — Walks through the one-line prompt change that asks for several answers with probabilities to restore output diversity. (not read: fetch limit)

### Further reading (crash courses)

- [Model Context Protocol crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Nine-part MCP course. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Fourteen-part course on building agentic systems. (not read: fetch limit)
- [Building RAG systems, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Course on building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring. (not read: fetch limit)
- [Quantization: run ML models on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Techniques to shrink models for small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [A crash course on causality, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed training. (not read: fetch limit)
- [5 ways to test ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Shadow, A/B, canary and related rollout tests. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-preserving training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six compression techniques with implementations. (not read: fetch limit)

## Packages and tools

- [Parlant](https://github.com/emcie-co/parlant) — Framework for customer-facing LLM agents where ARQ was evaluated. · area: ai-llm
- [DeepSeek V4-Pro](https://huggingface.co/deepseek-ai) — Open-weight 1.6T MoE model (49B active), 1M context, MIT licence; sponsor slot. · area: ai-llm

## Worth learning next

- Add an ARQ-style checklist to an agent's system prompt and measure rule adherence against plain CoT.
- Compare JSON prompting with Anthropic tool use or OpenAI structured outputs for a Node.js service that parses LLM output.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/8-techniques-to-generate-better-llm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dc0c3187d7ec1f)
