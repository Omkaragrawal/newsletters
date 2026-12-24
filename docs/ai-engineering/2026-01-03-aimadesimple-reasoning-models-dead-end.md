---
title: "Reasoning Models Are a Dead End [Breakdowns]"
source: "Artificial Intelligence Made Simple"
date: 2026-01-03
topic: ai-engineering
tags: [reasoning-models, agent-design, verification, llm-as-judge, reinforcement-learning]
link: "https://www.artificialintelligencemadesimple.com/p/reasoning-models-are-a-dead-end-breakdowns"
gmail_thread: "19b83ab5f8dd89df"
---

## Summary

An opinion essay arguing that training "reasoning" into model weights (chain-of-thought traces, RL on verifiable rewards) is a category error: reasoning is a search procedure with state, branching and backtracking, while training on surviving traces only captures the final path and rewards collapsing uncertainty early. The author proposes "reasoning as infrastructure": the model generates candidates, and an external loop holds state, scores candidates with explicit verifiers or judges, prunes, backtracks and decides when to stop. AlphaEvolve and Claude Code's tools-plus-subagents design are given as working examples, and the author points to his own open-source latent-space evolutionary reasoning prototype.

## Key takeaways

- Treat the LLM as a candidate generator inside a deterministic control loop (generate N, score with verifiers, prune, expand, backtrack) instead of expecting one forward pass to "think" correctly — the search tree becomes inspectable and debuggable.
- A reasoning trace is one surviving path through a large search tree; training on it teaches the look of reasoning but not the search (the dead ends and pruning criteria are never seen).
- Reasoning baked into weights is entangled with everything else, so fine-tuning one domain can regress another; external judges and thresholds can be changed without retraining the generator.
- Loop logic is ordinary code: e.g. "if score < 0.8, generate five more; after three failures, backtrack to step two" — cheap verifiers (does it compile, does the citation exist, is the arithmetic right) carry much of the value.
- Claimed economic consequence: a small model in a rigorous verify-and-retry loop can beat a far larger model answering zero-shot, so verifiers and loop design become the moat rather than the base model (the author's claim, not benchmarked here).
- Same pattern as RAG, tool use and unit tests: pull out what models do badly into infrastructure.

## Links

- [How to Teach LLMs to Reason for 50 Cents](https://www.artificialintelligencemadesimple.com/p/how-to-teach-llms-to-reason-for-50) — The author's write-up of a model-agnostic prototype that evolves a population of latent candidates scored by a tiny trained judge before decoding; reports a 73.1% win rate over baseline from a roughly $0.50 judge, with the evaluation set only available on request.
- [Iqidis](https://iqidis.ai/) — The author's legal-AI company, offering a sourced, privacy-focused assistant for lawyers.
- [Why data is an incomplete representation of reality](https://www.artificialintelligencemadesimple.com/p/why-data-is-an-incomplete-representation) — Argues datasets encode what their makers chose to measure, missing cultural, physical and minority knowledge, so data scale alone won't yield superhuman AI.
- [An engineer went from junior to principal](https://www.artificialintelligencemadesimple.com/p/an-engineer-went-from-junior-to-principal) — Argues promotion past senior depends on judgment and communication (reframing the mission, deciding what matters); linked as the guide on engineers explaining short-term pain. (not read: paywall)
- [How DeepMind built AI that evolves](https://www.artificialintelligencemadesimple.com/p/how-deepmind-built-ai-that-evolves) — Breakdown of AlphaEvolve's mutate-score-select loop and its results: a 48-multiplication 4x4 complex matrix method, about 0.7% of Google fleet compute recovered, a 23% Gemini kernel speedup; dollar figures are the author's estimates.
- [A new way to control language models (DGLM)](https://www.artificialintelligencemadesimple.com/p/a-new-way-to-control-language-model) — Explains Diffusion Guided Language Modeling: a diffusion model proposes a semantic embedding steered by simple linear classifiers, then an autoregressive decoder writes the text; new attributes need only a logistic-regression classifier, at the cost of extra latency.
- [How AI will change in 2026](https://www.artificialintelligencemadesimple.com/p/how-ai-will-change-in-2026) — The author's 2026 predictions across hardware, architectures, reasoning infrastructure, apps and distribution. (not read: paywall)
- [The low-tech revolution](https://www.artificialintelligencemadesimple.com/p/the-low-tech-revolution-why-ai-will) — Argues AI makes software adoption viable for thin-margin brownfield industries (farming, wholesale, trucking), with gains concentrating in platforms and large operators.
- [Scaling reinforcement learning will not lead to AGI](https://www.artificialintelligencemadesimple.com/p/scaling-reinforcement-learning-will) — Critiques RL as sample-hungry, fragile across seeds and shifts, and correlation-bound; suggests world models, active inference and latent-space reasoning instead.
- [How to use Claude Code for maximum output](https://www.artificialintelligencemadesimple.com/p/how-to-use-claude-code-for-maximum) — Guide arguing context management beats prompt wording, quality drops after about 15-20 turns, CLAUDE.md should stay small, and an explore-plan-code-commit flow works best. (not read: paywall)
- [How to build agentic AI agents](https://www.artificialintelligencemadesimple.com/p/how-to-build-agentic-aiagents) — Builds on Anthropic's agent guidance: prefer simple, transparent workflows with well-designed tool interfaces, keeping model-directed autonomy for the final steps.

## Packages and tools

- [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) — DeepMind's Gemini-powered evolutionary coding agent, cited as externalised search in practice · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Agentic coding tool cited for splitting work across deterministic tools and subagents · area: ai-llm

## Worth learning next

- Design patterns for verifier-driven agent loops (best-of-N, tree search, LLM-as-judge with code-based checks) in a Node.js service.
- How AlphaEvolve-style evaluate-and-select loops can be applied to tuning queries or configs in your own stack.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/reasoning-models-are-a-dead-end-breakdowns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b83ab5f8dd89df)
