---
title: "10 Essential AI Evaluation Concepts Explained, Simply"
source: "System Design One"
date: 2026-12-22
topic: ai-engineering
tags: [evals, llm-as-judge, rag, agent-evals, guardrails, llm-testing]
link: "https://newsletter.systemdesign.one/p/10-ai-evaluation-concepts"
gmail_thread: "1a29dbc68f89b3cc"
---

## Summary

A guest post (by the author of Into AI) walks through ten evaluation terms for LLM-based systems: evals, benchmarks, test datasets, rubrics, LLM-as-judge, pairwise comparison and Elo, RAG evals, agentic evals, regression testing, and guardrail evals. Each comes with a concrete example, such as a scored rubric prompt for a customer-support bot and the retrieval and generation metrics used for RAG. It closes with a minimal recipe: 50 to 100 real inputs, a rubric, an LLM judge run on every prompt or model change, and every user-found bug added to the dataset.

## Key takeaways

- Start small: 50 to 100 real product inputs, a written rubric and an LLM judge run on every prompt, model or config change, with each bug a user reports added as a new test case.
- Make the judge prompt return structured JSON with per-criterion points, quoted unsupported claims, a score and a verdict; a heavy penalty for claims the policy doesn't allow catches confident hallucinated offers.
- Known judge biases and fixes: verbosity bias and polish bias (say so in the prompt), self-family preference (use a judge from another model family), positional bias (rerun with order swapped), and run-to-run variance (temperature 0, several runs, report median or majority).
- Pin the judge to an exact model identifier, not a moving alias, and periodically re-score a human-labelled set to detect judge drift.
- Evaluate RAG in two halves: retrieval (Hit Rate@K, Recall@K, MRR, Precision@K, nDCG@K against ground-truth chunks) and generation (faithfulness, hallucination rate = 1 minus faithfulness, answer correctness as claim-level F1, answer relevancy, negative rejection rate).
- Public benchmarks saturate and leak into training data (MedQA above 95%; SWE-bench Verified contamination), so internal evals on your own data matter more than leaderboard scores.
- Agentic evals grade the whole trajectory (tool calls, intermediate results, recovery), not just the final answer; guardrail evals track pass rate on legitimate traffic, block rate on malicious traffic and added latency.

## Links

- [10 Essential AI Evaluation Concepts Explained, Simply](https://newsletter.systemdesign.one/p/10-ai-evaluation-concepts) — The post itself, free to read.
- [MedQA benchmark results](https://www.vals.ai/benchmarks/medqa) — Cited as an example of a saturated benchmark where recent frontier models score above 95%. (not read: from issue text)
- [Arena](https://arena.ai/) — The crowd-voting platform (formerly LMArena) where users pick between two anonymous model answers; rankings use a Bradley-Terry model on an Elo-like scale. (not read: from issue text)
- [Are LLMs completely memoryless? (Into AI)](https://www.intoai.pub/i/186643994/are-llms-completely-memoryless) — Linked for the point that RAG grounds answers in external sources rather than the model's internal knowledge. (not read: from issue text)
- [How to evaluate your RAG pipeline (Into AI)](https://www.intoai.pub/p/how-to-evaluate-your-rag-pipeline) — The author's longer guide to building a ground-truth chunk dataset and measuring retrieval. (not read: from issue text)
- [Into AI](https://www.intoai.pub/) — The guest author's AI engineering newsletter. (not read: from issue text)

## Packages and tools

- [Arena](https://arena.ai/) — Pairwise human-preference leaderboard for LLMs (formerly LMArena). · area: ai-llm
- [SWE-bench](https://www.swebench.com/) — Benchmark of real GitHub issues for coding agents; the Verified subset stopped being reported by OpenAI over contamination. · area: ai-llm

## Worth learning next

- Build a small eval harness for a Node.js LLM feature: JSONL test set, rubric judge returning JSON, run in CI on every prompt change
- RAG retrieval metrics (Recall@K, MRR, nDCG) on your own chunked documents before tuning generation
- Guardrail layer design and measuring its false positive rate and added latency

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/10-ai-evaluation-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29dbc68f89b3cc)
