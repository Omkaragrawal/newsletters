---
title: "Claude Code's /goal Command"
source: "Daily Dose of Data Science"
date: 2026-05-15
topic: llm-usage
tags: [claude-code, coding-agents, agent-loop, ai-coding]
link: "https://blog.dailydoseofds.com/p/claude-codes-goal-command"
gmail_thread: "19e288d92a402ca3"
---

## Summary

A guide to Claude Code's `/goal` command, which keeps a session working across turns until a separate evaluator model (Haiku by default) judges from the transcript that a stated completion condition is met. It explains how the evaluator loop works, how to write conditions that can actually be verified, the three modes it runs in, how it differs from `/loop`, stop hooks and auto mode, and its limits. It ends with project setup tips (CLAUDE.md, PostToolUse hooks, auto mode) for reliable unattended runs.

## Key takeaways

- Write the goal as an observable end state the evaluator can see in the transcript, e.g. `/goal all tests in test/auth pass and the lint step is clean`; "the app is production-ready" fails because no command output proves it.
- The evaluator never runs tools or reads files itself; if Claude doesn't print the test result or diff, the condition can't be verified.
- There is no built-in token budget, so add a cap in the condition ("stop after 20 turns"); vague goals either loop and burn tokens or let the evaluator hallucinate success.
- Split compound objectives into sequential goals, each with its own verifiable finish line.
- Pick the right mechanism: `/goal` for work with a defined end, `/loop` for time-based polling, stop hooks for configured deterministic checks across sessions, auto mode to skip per-tool prompts within a turn; auto mode + `/goal` gives true unattended runs.
- Conditions can be up to 4,000 characters and should state the end state, how to prove it, what must not change, and an optional turn/time cap; `claude -p "/goal ..."` runs the loop non-interactively.
- `/goal` is unavailable in untrusted workspaces or when `disableAllHooks` / `allowManagedHooksOnly` is set.

## Links

- [Anatomy of the .claude/ folder](https://www.dailydoseofds.com/p/anatomy-of-the-claude-folder/) — The newsletter's earlier deep dive on what lives in a project's .claude directory (settings, commands, hooks, agents). (not read: fetch limit)

### Further reading from the issue

- [Model Context Protocol crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a 9-part MCP course. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on building agentic systems. (not read: fetch limit)
- [A crash course on building RAG systems, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring. (not read: fetch limit)
- [Quantization: run models on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Quantization techniques for large models on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [A crash course on causality, part 1](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed training. (not read: fetch limit)
- [5 ways to test ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Safely testing new models in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-preserving training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to compress ML models. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI; `/goal` adds evaluator-checked multi-turn runs. · area: ai-llm

## Worth learning next

- Claude Code hooks (PostToolUse, Stop) to run lint and type-checks automatically during long agent runs on a Node.js repo.
- Writing machine-checkable acceptance criteria (tests, build output) so agents and reviewers share one definition of done.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/claude-codes-goal-command
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e288d92a402ca3)
