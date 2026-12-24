---
title: "Prompt, Context, Harness & Loop Engineering"
source: "Daily Dose of Data Science"
date: 2026-07-04
topic: ai-engineering
tags: [agents, context-engineering, prompt-engineering, agent-harness, agent-loops, data-visualization]
link: "https://blog.dailydoseofds.com/p/prompt-context-harness-and-loop-engineering"
gmail_thread: "19f29fa38ebdf0e2"
---

## Summary

The issue frames an agent as a plain while loop (model runs, asks for tools, tool results go back into context, repeat until no more tool calls) and then names four layers of engineering that each wrap the previous one: prompt engineering for a single call, context engineering for everything the model sees on a turn, harness engineering for the code around the model, and loop engineering for runs that go many turns without a human prompting each step. The second half is a quick visual tour of eleven plots every data scientist should know, from KS and QQ plots to SHAP, ROC, PR, elbow, silhouette and partial dependence plots.

## Key takeaways

- An autonomous loop can't be trusted to say when it is done: stop it on real signals, such as a turn and token cap, a no-progress detector for repeated calls, and a completion check by a separate model or a deterministic test.
- The four layers zoom out rather than compete: prompt (one call's wording), context (what fills the window this turn), harness (tools, parsing, retries, sub-agents, verifiers), loop (goal and stop conditions for a whole run).
- Context engineering is ranking and cutting: retrieve then rerank, keep key facts away from the middle of the window where accuracy drops, summarise old turns, evict stale tool output and push large blobs to files.
- The harness owns reliability: it defines tools, parses calls, retries on failure, routes work to sub-agents and runs a verifier (tests, schema checks) on the result.
- Plot cheat sheet: KS compares two CDFs by their maximum gap; the silhouette curve beats the elbow curve when there are many clusters; cumulative explained variance picks the number of PCA components; 1-way and 2-way partial dependence plots show how the target moves with one or two features.

## Links

- [AI Agents crash course Part 10: ReAct from scratch](https://www.dailydoseofds.com/ai-agents-crash-course-part-10-with-implementation/) — The authors' earlier pure-Python implementation of the ReAct loop that most agent frameworks follow. (not read: fetch limit)
- [LLMOps crash course Part 5: prompt engineering](https://www.dailydoseofds.com/llmops-crash-course-part-5/) — Course chapter on shaping a single call: roles, instructions, few-shot examples, chain-of-thought and structured output formats. (not read: fetch limit)
- [LLMOps crash course Part 6: context engineering](https://www.dailydoseofds.com/llmops-crash-course-part-6/) — Course chapter on deciding what enters the context window: retrieval, memory, prior turns and tool outputs. (not read: fetch limit)
- [The anatomy of an agent harness](https://www.dailydoseofds.com/p/the-anatomy-of-an-agent-harness/) — Breakdown of the code around the model: tool definitions, call parsing, retries, sub-agent routing and verification. (not read: fetch limit)
- [Loop engineering, clearly explained](https://www.dailydoseofds.com/p/loop-engineering-clearly-explained/) — The full write-up behind this issue: from a basic while loop to a self-finishing run, with code for stop conditions, handling context rot over long runs and keeping the checker separate from the maker. (not read: fetch limit)
- [A crash course on model interpretability, Part 1](https://www.dailydoseofds.com/a-crash-course-on-model-interpretability-part-1/) — Start of a three-part series on explaining model predictions, including SHAP and partial dependence. (not read: fetch limit)
- [Formulating the PCA algorithm from scratch](https://www.dailydoseofds.com/formulating-the-principal-component-analysis-algorithm-from-scratch/) — Derivation of principal component analysis, useful for reading cumulative explained variance plots. (not read: fetch limit)

## Worth learning next

- Add explicit stop conditions (turn cap, repeated-call detector, test-based completion check) to any agent loop you run in a Node.js worker.
- Build a small verifier step into an agent harness: run tests or validate a JSON schema before accepting the result.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/prompt-context-harness-and-loop-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f29fa38ebdf0e2)
