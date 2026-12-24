---
title: "6 Automatic Optimization Methods for LLM Systems"
source: "Daily Dose of Data Science"
date: 2026-07-31
topic: ai-engineering
tags: [prompt-optimization, dspy, evals, ai-agents]
link: "https://blog.dailydoseofds.com/p/6-automatic-optimization-methods"
gmail_thread: "19fb9efd748e4ab5"
---

## Summary

Avi Chawla compares six methods that improve an LLM system by automatically editing text
(prompts, few-shot examples, code or a training script) instead of training weights:
OPRO, MIPROv2, TextGrad, GEPA, AlphaEvolve and Karpathy's AutoResearch. All share one loop:
an LLM proposes a change, an evaluator scores it, and the best changes survive. They differ
in what they edit and how much feedback they read, from a single score to full execution
traces, and each has a clear cost or failure mode.

## Key takeaways

- The common skeleton is propose, score, keep the best; pick a method by what you are
  editing and what you can measure cleanly, because none wins everywhere.
- OPRO (DeepMind) shows the optimiser LLM a leaderboard of past prompts and scores; it needs
  only a score, but plateaus on hard tasks and is sensitive to the meta-prompt wording.
- MIPROv2 (DSPy) jointly searches instruction wording and few-shot examples (bootstrapped
  from runs that got the right answer) with Bayesian search; good with a few hundred labelled
  examples, but its candidate pool is fixed up front and trials are costly.
- TextGrad (Stanford) passes natural-language "gradients" backward through a graph of LLM
  calls with a PyTorch-like API; feedback becomes unstable beyond 3-4 nodes and each step
  costs several calls.
- GEPA (Berkeley) reads whole execution traces, diagnoses failures and keeps a Pareto set so
  narrow specialists aren't averaged away; it needs far fewer rollouts than RL but depends on
  rich traces.
- AlphaEvolve evolves code diffs with two Gemini models and automatic evaluators (it found a
  4x4 matrix multiplication with fewer multiplications and a production scheduler), and
  AutoResearch has an agent edit a training script, run a fixed 5-minute experiment and
  commit or `git reset`; both need machine-checkable, comparable results, and the greedy
  commit-only loop can get stuck in a local optimum.

## Links

- [LLMOps crash course, part 1](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — Opening lesson of the LLMOps course: what AI engineering and LLMOps are, the layered AI application stack (application, model development, infrastructure) and core LLM ideas such as autoregressive generation, emergent abilities and hallucination.
- [How to beat GRPO without touching model weights](https://www.dailydoseofds.com/p/how-to-beat-grpo-without-touching-model-weights/) — Earlier deep dive on GEPA: a reflection LLM reads full rollout traces and rewrites prompts, with Pareto candidate selection and a DSPy example. See the [note](../ml-fundamentals/2026-05-02-avichawla-beat-grpo-without-touching-weights.md).
- [Reinforcement learning course, part 1](https://www.dailydoseofds.com/rl-course-part-1/) — First lesson of the newsletter's RL course, linked as the baseline GEPA is compared against. (not read: fetch limit)

### Industry ML resources

- [MCP crash course (9 parts)](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Course on the Model Context Protocol, from basics to building servers and clients. (not read: fetch limit)
- [AI agents crash course (14 parts)](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Course on building agentic systems with implementations. (not read: fetch limit)
- [Building RAG systems crash course](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Course on building, evaluating and scaling real-world RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring used in many NLP systems. (not read: fetch limit)
- [Quantization: run ML models on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Techniques for shrinking models so large ones run on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Producing prediction intervals or sets with statistical guarantees. (not read: fetch limit)
- [A crash course on causality](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Using causal inference to answer business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to scaling and implementing ML training. (not read: fetch limit)
- [5 ways to test ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Techniques for safely testing new models in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Building privacy-first ML systems with federated learning. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Guide to knowledge distillation, pruning, low-rank factorisation and quantisation, with a PyTorch distillation example.

## Packages and tools

- [DSPy](https://github.com/stanfordnlp/dspy) — Framework for programming LLM pipelines; ships the MIPROv2 and GEPA optimisers. · area: ai-llm
- [TextGrad](https://github.com/zou-group/textgrad) — Optimises multi-step LLM pipelines by back-propagating natural-language feedback, with a PyTorch-like API. · area: ai-llm
- [GEPA](https://github.com/gepa-ai/gepa) — Reflective prompt optimiser that reads execution traces and keeps a Pareto frontier of candidates. · area: ai-llm
- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's setup where a coding agent edits a training script, runs short experiments and commits only improvements. · area: ai-llm
- [Zep](https://www.getzep.com/) — Sponsor: agent memory service that serves a prompt-ready context block to custom agents or MCP clients. · area: ai-llm

## Worth learning next

- Build an eval set for one LLM feature in a Node.js service, then try DSPy's MIPROv2 or
  GEPA against it to see how much prompt optimisation buys.
- Trace-based debugging of agents: what to log so failures can be diagnosed automatically.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/6-automatic-optimization-methods
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fb9efd748e4ab5)
