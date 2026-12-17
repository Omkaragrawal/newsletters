---
title: "Sol vs. Neon: the harness matters"
source: "Towards Data Science"
date: 2026-12-01
topic: ai-engineering
tags: [agent-harness, coding-agents, speculative-decoding, prompt-caching, tool-calling, digest]
link: ""
gmail_thread: "1a22eb1b47a275ba"
---

## Summary

The TDS daily for November 30. The lead piece compares GPT-6.2 Sol and Gemini 4 Neon for coding and finds the agent harness moves results as much as the model. Other picks cover why speculative decoding barely helps agents without a prompt cache, a benchmark that finds a ~16-tool crossover between plain tool calling and "code mode", testing LLM state tracking, forecasting baselines and a toy interpretability study.

## Key takeaways

- The harness can matter as much as the model: on a neutral harness Neon solved 12.8% vs Sol 11.6%, but in their own tools Neon reached 39.0% (Antigravity) while Sol dropped to 8.3% (Codex).
- Agent steps are prefill-bound: speculative decoding sped up single code/JSON/tool-call generations 1.4-1.7x but made replayed ~4k-token agent steps 6% slower without caching.
- Turn on prefix (KV) caching first: reusing the shared system prompt, tool schemas and history served 92.8% of prompt tokens and made steps 3.36x faster; with it, the draft model added only 1.10x.
- Plain tool calling is cheaper and more reliable up to roughly 16 tools; beyond that, code mode (the model writes a sandboxed script that calls tools) wins, e.g. 3,754 vs 16,653 median tokens at 100 tools.
- For fan-out over 100 items, code mode used about 120x fewer tokens and ran ~18x faster because intermediate results stay out of the context.

## Links

### Today's latest

- [GPT-6.2 Sol vs. Gemini 4 Neon for Coding in Codex and Antigravity](https://towardsdatascience.com/gpt-62-sol-vs-gemini-4-neon-for-coding-in-codex-and-antigravity/) — Compares the two models on a vendor benchmark and on the author's own builds; scores swing hugely between a neutral harness and each vendor's own tool, and the author picks Sol in Codex mainly for lower token cost.
- [Speculative Decoding Makes Tool Calls Faster. Agents Need a Cache.](https://towardsdatascience.com/speculative-decoding-makes-tool-calls-faster-agents-need-a-cache/) — llama.cpp experiments showing a draft model helps decode but agents spend their time in prefill, so a prompt/KV cache over the shared prefix is the real win.
- [Why a Weekday Average Beat SARIMAX on Buckethead's Wikipedia Traffic](https://towardsdatascience.com/why-a-weekday-average-beat-sarimax-on-bucketheads-wikipedia-traffic/) — A simple seasonal baseline outperformed a SARIMAX model on a page-traffic forecast (not read: from issue text).
- [How to Test LLM State Tracking With a StateBench-Style Deployment Log](https://towardsdatascience.com/how-to-test-llm-state-tracking-with-a-statebench-style-deployment-log/) — Building a test that checks whether a model keeps track of changing state across a deployment log (not read: from issue text).
- [Superposition vs. Clean Neurons Tested in a 40-Neuron Toy Model](https://towardsdatascience.com/superposition-vs-clean-neurons-tested-in-a-40-neuron-toy-model/) — A small interpretability experiment on when features share neurons (not read: from issue text).
- [ShipAI: Prompt Regression Tester](https://towardsdatascience.com/prompt-regression-tester/) — A showcased project that reruns prompts against saved cases to catch regressions (not read: from issue text).

### Reader favorites

- [AI Math Proofs Aren't Knowledge Until Someone Explains Them](https://towardsdatascience.com/ai-math-proofs-arent-knowledge-until-someone-explains-them/) — Argues machine-generated proofs need human explanation to count as understanding (not read: from issue text).
- [Code Mode vs. Tool Calling Benchmarks Find a 16-Tool Crossover](https://towardsdatascience.com/code-mode-vs-tool-calling-benchmarks-find-a-16-tool-crossover/) — Tests tool calling, code mode, tool search and a CLI baseline on 12 tasks across five local models; tool calling wins at small tool counts, code mode at large ones and for fan-out.
- [CoreWeave Connects Custom Training Loops to Model Serving](https://thenewstack.io/coreweave-forge-training-loops/) — The New Stack on CoreWeave Forge linking custom training loops to serving (not read: from issue text).

## Packages and tools

- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Local LLM inference engine used for the speculative decoding and prompt-cache experiments · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent, the harness Sol was tested in · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic coding IDE, the harness Neon was tested in · area: ai-llm

## Worth learning next

- Prefix/KV caching and stable prompt layout for agent loops (put tool schemas and system prompt first).
- When to switch an agent from per-call tools to a sandboxed code-execution tool.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22eb1b47a275ba)
