---
title: "Karpathy Said Something You'll Regret Ignoring"
source: "Daily Dose of Data Science"
date: 2026-07-23
topic: ai-engineering
tags: [rag, hallucinations, agent-evals, agent-memory, knowledge-graphs, agentic-engineering]
link: "https://blog.dailydoseofds.com/p/karpathy-said-something-youll-regret"
gmail_thread: "19f8bef379402e14"
---

## Summary

Starting from Karpathy's point that you stay responsible for agent-written code, the issue looks at a RAG failure you can't spot by reading the output: when retrieval only partly covers a question, the model quietly fills the gap from its own weights. Using the eval skill in Google's Agents CLI, Claude Code wrote a custom "corpus_abstention" rubric, generated 33 scenarios and traced the leaks to one permissive line in the agent's instructions. The second half covers a study of 12 agent memory systems that finds reliability is decided at write time (how structure is added during extraction), not at query time.

## Key takeaways

- The dangerous RAG case is partial coverage, not off-topic questions: topically right context plus model knowledge for the rest, with nothing in the output marking which part is which.
- Score each eval case with one categorical verdict (grounded answer, correct abstention, ungrounded answer, mixed leakage, wrong abstention) instead of one blended score, so the number is stable enough to trend across runs.
- Split eval scenarios by where failure can happen: in-corpus, off-domain, out-of-corpus but plausible, and boundary cases where the topic is covered but a detail isn't.
- Baseline was 19 of 33; 6 of 15 in-corpus answers cited the right doc and still added an unsupported claim. Removing "you may answer simple questions without lookup" and forcing retrieval took it to 30 of 33 and ungrounded answers to 0.
- Agent memory: structure must be set at extraction time; schema-less graphs fill with generic nodes no query can filter, and append-only stores return stale facts ("hallucinations of the past").
- A bigger backbone model rarely changes which memory pipeline wins; heavily structured systems can cost orders of magnitude more per query, so keep maintenance local rather than rewriting the store on each change.

## Links

- [Google Agents CLI](https://github.com/google/agents-cli) — Google's CLI for building and evaluating agents; its eval skill was used to write the corpus_abstention rubric and scenarios. (not read: fetch limit)
- [Agent memory systems study (arXiv 2606.24775)](https://arxiv.org/pdf/2606.24775) — Paper that splits 12 agent memory systems into representation, extraction, retrieval and maintenance stages and finds write-time structure decides correctness. (not read: fetch limit)
- [Graphiti](https://github.com/getzep/graphiti) — Zep's open-source temporal knowledge-graph memory for agents. (not read: fetch limit)
- [Hands-on: agent memory is only as good as its schema](https://www.dailydoseofds.com/p/hands-on-agent-memory-is-only-as-good-as-its-schema/) — Walk-through of defining a Pydantic ontology in Zep with custom entity and edge types and constraints, and the pipeline that turns conversations into typed memory. (not read: fetch limit)

### Further reading from the issue

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on building agentic systems. (not read: fetch limit)
- [RAG crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise sentence scoring. (not read: fetch limit)
- [Quantization](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Running large models on small hardware. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction sets with statistical guarantees. (not read: fetch limit)
- [Causality crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed ML training. (not read: fetch limit)
- [Testing ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Five ways to test new models safely in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-first ML training. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to compress ML models. (not read: fetch limit)

## Packages and tools

- [Agents CLI](https://github.com/google/agents-cli) — Google's agent CLI with an eval skill for custom rubrics and generated test scenarios. · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Open-source temporal knowledge-graph memory layer for agents, from Zep. · area: ai-llm
- [Zep](https://www.getzep.com/) — Agent memory platform built on Graphiti, with typed entity and edge schemas. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent used to read the agent, plan the eval and fix the instruction. · area: ai-llm

## Worth learning next

- Build a partial-coverage eval set for a RAG endpoint you own, with a categorical verdict per case, and run it in CI.
- Typed extraction schemas for agent memory (entities, edges, constraints) and how updates invalidate old facts.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/karpathy-said-something-youll-regret
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8bef379402e14)
