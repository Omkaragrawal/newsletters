---
title: "29 LLM Evaluation Concepts Every Engineer Needs to Know"
source: "System Design One"
date: 2026-04-27
topic: ai-engineering
tags: [llm-evals, llm-as-judge, rag-evaluation, golden-set, regression-testing]
link: "https://newsletter.systemdesign.one/p/llm-evals"
gmail_thread: "19dcec74572bf401"
---

## Summary

A guest post by the engineer who leads evals at Zomato (where he built Gavel, an internal LLM eval platform), written for software engineers rather than ML researchers. It explains why normal testing instincts fail for LLMs (non-determinism, fuzzy correctness, silent regressions), defines the core vocabulary (criteria, rubrics, test cases, golden sets, thresholds, coverage), and compares scoring methods from code heuristics to LLM-as-judge. It then covers RAG evaluation, offline versus online evals, prompt versioning, benchmarks and contamination, common anti-patterns, and ends with a five-layer eval stack and a three-step MVP.

## Key takeaways

- Start with an eval MVP: a 50-example golden set (30 representative plus 20 edge cases, ideally from real queries), one deterministic code check, and one LLM-judge prompt for your most important quality dimension.
- With LLMs a passing test is a data point, not a verdict: run evals many times, report mean and variance, and only trust a score change (say 4.1 to 4.3) if it beats the noise.
- Run evals at temperature 0 for reproducibility; if production uses a higher temperature, test there too and accept noisier results.
- Pairwise judging ("which of these two is better?") is more reliable than pointwise scoring but costs about twice as much, so use the strongest judge offline as a pre-deploy gate and cheap heuristics or small judges online.
- Calibrate any LLM judge against human scores on a sample before trusting it, and recalibrate after changing judge model or prompt.
- RAG triad: faithfulness (answer grounded in retrieved context), answer relevance (answers the question) and context precision (retrieval fetched the right documents); each failure points to a different fix (prompt, knowledge base, or retrieval/chunking/re-ranking).
- Anti-patterns: vibe checks, single-sample runs, Goodhart's law (rewarding length or confidence), golden sets that don't match production traffic, and ignoring the 8% tail of failures.

## Packages and tools

- [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) — Hugging Face's benchmark leaderboard for open-weight models · area: ai-llm
- [Chatbot Arena (LMArena)](https://lmarena.ai/) — Ranks models by crowd-sourced pairwise human preferences · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review, with a new Slack agent for the whole SDLC (sponsor of the issue) · area: ai-llm

## Worth learning next

- Building a small eval harness for a Node.js LLM feature: golden set in version control, heuristic checks, and a judge prompt run in CI.
- Measuring retrieval quality separately from generation in a RAG pipeline (context precision, faithfulness).
- Basic statistics for comparing two prompt versions (variance, confidence intervals, sample size).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/llm-evals
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dcec74572bf401)
