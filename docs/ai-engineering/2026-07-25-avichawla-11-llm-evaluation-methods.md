---
title: "11 LLM Evaluation Methods"
source: "Daily Dose of Data Science"
date: 2026-07-25
topic: ai-engineering
tags: [llm-evals, llm-as-judge, agent-evaluation, attention, kv-cache]
link: "https://blog.dailydoseofds.com/p/11-llm-evaluation-methods"
gmail_thread: "19f962c7722fbb6e"
---

## Summary

The main piece walks through eleven ways to evaluate LLM output and when each fits: reference-overlap metrics (BLEU, ROUGE), embedding similarity (BERTScore), judge-model methods (G-Eval, pairwise LLM-as-judge, juries), human evaluation, deterministic decision trees (DAG), agent trajectory scoring, multi-turn evaluation and safety classifiers. The opening item explains Kimi K3's delta attention, which replaces the growing KV cache with one fixed-size memory matrix that is updated by writing only the difference between what it currently returns and what should be stored.

## Key takeaways

- A correct paraphrase can score near zero on BLEU because BLEU counts n-gram overlap with the reference; that single failure is why evaluation splits into several methods with different ideas of "correct".
- Use BLEU (precision, corpus level, several references) for translation-like tasks and ROUGE (recall; ROUGE-L tolerates reordering) for summarisation, but pair recall with a precision-side metric because recall alone rewards long answers.
- BERTScore values sit in a narrow high band, so compare systems with it rather than reading it as accuracy, and match the embedding model to the domain and language.
- Judge pitfalls: judges favour a position and longer answers, so randomise order and control for length; write criteria as a concrete checklist, run at low temperature and calibrate against a small human-labelled set.
- A jury of judges from different model families removes single-judge bias (including a preference for its own family); several small models often beat one big judge for less money.
- Put cheap deterministic checks at the root of a DAG scorer so failing outputs exit before any model call.
- For agents, score the path and the outcome separately, because a lucky right answer can hide redundant or forbidden tool calls; this needs tracing first.
- Treat safety (PII, toxicity, bias) as a gate, never as a term in an average score, or a single leak gets hidden by a good mean.
- Delta attention gives linear cost and fixed memory but only approximate recall of any one token, so production models interleave a few full-attention layers with many linear ones.

## Links

- [Kimi K3: Open Frontier Intelligence](https://www.kimi.com/blog/kimi-k3) — Moonshot's announcement of Kimi K3, which the issue cites for its delta-attention design holding about a million tokens of context. (not read: fetch limit)
- [11 LLM evaluation methods (web version)](https://blog.dailydoseofds.com/p/11-llm-evaluation-methods) — The issue itself with the diagram of all eleven methods. (not read: fetch limit)

### LLMOps crash course

- [Part 1: fundamentals of LLMOps](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — Course opener on what LLMOps covers. (not read: fetch limit)
- [Part 2: core building blocks of LLMs](https://www.dailydoseofds.com/llmops-crash-course-part-2/) — Tokens, embeddings and other building blocks. (not read: fetch limit)
- [Part 3: attention, transformers, mixture-of-experts, pretraining and fine-tuning](https://www.dailydoseofds.com/llmops-crash-course-part-3/) — Key model components. (not read: fetch limit)
- [Part 4: decoding strategies and generation parameters](https://www.dailydoseofds.com/llmops-crash-course-part-4/) — Decoding and the lifecycle of LLM apps. (not read: fetch limit)
- [Part 5: context and prompt engineering](https://www.dailydoseofds.com/llmops-crash-course-part-5/) — In-context learning and prompting techniques. (not read: fetch limit)
- [Part 6: prompt versioning and defensive prompting](https://www.dailydoseofds.com/llmops-crash-course-part-6/) — Versioning prompts and techniques such as role prompting. (not read: fetch limit)
- [Part 7: context engineering](https://www.dailydoseofds.com/llmops-crash-course-part-7/) — Context types and retrieval-centred construction. (not read: fetch limit)
- [Part 8: memory and dynamic context](https://www.dailydoseofds.com/llmops-crash-course-part-8/) — Short and long-term memory and agent failure modes. (not read: fetch limit)
- [Part 9: evaluation fundamentals](https://www.dailydoseofds.com/llmops-crash-course-part-9/) — Core evaluation concepts for LLM apps. (not read: fetch limit)
- [Part 10: evaluation benchmarks and tooling](https://www.dailydoseofds.com/llmops-crash-course-part-10/) — Task-specific benchmarks and tools. (not read: fetch limit)
- [Part 11: multi-turn, tool-use evaluation, tracing and red teaming](https://www.dailydoseofds.com/llmops-crash-course-part-11/) — Evaluating conversations and agents. (not read: fetch limit)
- [Part 12: fine-tuning, LoRA/QLoRA, RLHF, DPO, GRPO](https://www.dailydoseofds.com/llmops-crash-course-part-12/) — Parameter-efficient tuning and alignment. (not read: fetch limit)
- [Part 13: inference optimisation](https://www.dailydoseofds.com/llmops-crash-course-part-13/) — KV caching, PagedAttention, FlashAttention, speculative decoding. (not read: fetch limit)
- [Part 14: LLM serving fundamentals](https://www.dailydoseofds.com/llmops-crash-course-part-14/) — API access versus self-hosting with vLLM. (not read: fetch limit)

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM evaluation and observability platform from Comet with built-in BLEU, ROUGE, BERTScore, G-Eval, juries, trajectory and moderation metrics over traced data. · area: ai-llm
- [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3) — Moonshot's open-weight model using delta attention for long context. · area: ai-llm

## Worth learning next

- Building a small human-labelled calibration set and measuring judge agreement against it.
- Tracing agent runs (OpenTelemetry-style spans) so trajectories can be scored.
- Linear attention and state-space style memory versus a full KV cache.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/11-llm-evaluation-methods
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f962c7722fbb6e)
