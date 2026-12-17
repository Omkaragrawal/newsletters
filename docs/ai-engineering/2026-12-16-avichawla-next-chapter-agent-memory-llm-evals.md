---
title: "The Next Chapter of Agent Memory!"
source: "Daily Dose of Data Science"
date: 2026-12-16
topic: ai-engineering
tags: [agent-memory, evals, llm-as-judge, redis, context-engineering]
link: "https://blog.dailydoseofds.com/p/the-next-chapter-of-agent-memory"
gmail_thread: "1a27bb84eafb4902"
---

## Summary

Two parts. A Redis-sponsored walkthrough of an agent memory design that keeps both extracted facts and the original conversations, linked to each other, tested on an approval-audit dataset. Then a reference list of 11 LLM evaluation methods, from BLEU and ROUGE to LLM juries, decision-tree scoring, trajectory accuracy, multi-turn and safety evals, with when each fits and its traps.

## Key takeaways

- Store extracted memories with a pointer back to the source conversation: search the short facts, then fetch the original messages only when an answer needs evidence. In the test this returned all required quotes while using 78.5% fewer input tokens than sending full history.
- Retention matters for memory: a fact whose source conversation has expired can no longer be backed by evidence, so set session retention with audits in mind (the test used 90 days for sessions, 365 for facts).
- BLEU (precision on n-grams) and ROUGE (recall) punish correct paraphrases; BERTScore handles paraphrase but its scores sit in a narrow band and are only useful for comparing systems.
- For LLM judges: write criteria as a concrete checklist, run at low temperature, calibrate on a small human-labelled set, randomise answer order and control for length, since judges favour position and longer answers.
- An LLM jury should mix model families; three copies of one model average away noise but not shared bias, and several small judges often beat one large judge on cost.
- Score agent trajectory and outcome separately (a lucky right answer can hide a broken path), and treat safety checks (PII, toxicity) as a gate, never as one term in an average.

## Links

- [LLMOps crash course, part 1](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — The fundamentals part of the newsletter's LLMOps series, linked as the source of the 11 evaluation methods. (not read: from issue text)
- [What is temperature in LLMs](https://www.dailydoseofds.com/p/what-is-temperature-in-llms/) — Explainer on sampling temperature, linked from the advice to run judges at a low temperature. (not read: from issue text)
- [Opik repository](https://github.com/comet-ml/opik) — Open-source LLM evaluation and observability platform that ships most of the 11 metrics as built-ins over traced production data. (not read: from issue text)

### LLMOps course series

- [Part 2: core building blocks of LLMs](https://www.dailydoseofds.com/llmops-crash-course-part-2) — (not read: from issue text)
- [Part 3: attention, transformers, MoE, pretraining and fine-tuning](https://www.dailydoseofds.com/llmops-crash-course-part-3) — (not read: from issue text)
- [Part 4: decoding strategies and generation parameters](https://www.dailydoseofds.com/llmops-crash-course-part-4) — (not read: from issue text)
- [Part 5: context and prompt engineering](https://www.dailydoseofds.com/llmops-crash-course-part-5) — (not read: from issue text)
- [Part 6: prompt versioning and defensive prompting](https://www.dailydoseofds.com/llmops-crash-course-part-6) — (not read: from issue text)
- [Part 7: context engineering and retrieval-centric inputs](https://www.dailydoseofds.com/llmops-crash-course-part-7) — (not read: from issue text)
- [Part 8: memory and temporal context in agents](https://www.dailydoseofds.com/llmops-crash-course-part-8) — (not read: from issue text)
- [Part 9: evaluation methods](https://www.dailydoseofds.com/llmops-crash-course-part-9) — (not read: from issue text)
- [Part 10: evaluation benchmarks and tooling](https://www.dailydoseofds.com/llmops-crash-course-part-10) — (not read: from issue text)
- [Part 11: multi-turn, tool-use evals, tracing and red teaming](https://www.dailydoseofds.com/llmops-crash-course-part-11) — (not read: from issue text)
- [Part 12: fine-tuning, LoRA/QLoRA, RLHF, DPO, GRPO](https://www.dailydoseofds.com/llmops-crash-course-part-12/) — (not read: from issue text)
- [Part 13: inference optimization, KV cache, PagedAttention, speculative decoding](https://www.dailydoseofds.com/llmops-crash-course-part-13/) — (not read: from issue text)
- [Part 14: LLM serving and vLLM](https://www.dailydoseofds.com/llmops-crash-course-part-14) — (not read: from issue text)

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM evaluation and tracing platform with BLEU, ROUGE, G-Eval, juries, trajectory and moderation metrics. · area: observability
- [Redis](https://redis.io/) — In-memory database; its Iris Agent Memory service stores session history plus extracted long-term memories linked to their source. · area: databases-orms
- [Onyx](https://github.com/onyx-dot-app/onyx) — Self-hostable, MIT-licensed AI chat platform with agents, RAG over 40+ connectors, MCP and a code interpreter (sponsored mention). · area: ai-llm
- [Streamlit](https://streamlit.io/) — Python app framework used for the three-way memory comparison demo. · area: frontend-ui
- [OpenRouter](https://openrouter.ai/) — API gateway to many LLMs, used for the answering model in the test. · area: ai-llm

## Worth learning next

- Add source pointers (conversation id, message range) to every memory an agent stores, and measure evidence recall, not just answer accuracy.
- Build a small pairwise LLM-judge eval with randomised order and a human-labelled calibration set.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-next-chapter-of-agent-memory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27bb84eafb4902)
