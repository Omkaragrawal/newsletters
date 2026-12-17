---
title: "Agent Loop vs. Harness vs. Factory"
source: "Daily Dose of Data Science"
date: 2026-12-15
topic: llm-usage
tags: [coding-agents, software-factory, agent-harness, prompt-optimization, agent-evals]
link: "https://blog.dailydoseofds.com/p/agent-loop-vs-harness-vs-factory"
gmail_thread: "1a276be79a9b19d5"
---

## Summary

The issue separates three layers of coding agents: the loop (model calls a tool, reads the result, decides the next step), the harness that wraps the loop with tools, memory, context and guardrails (Claude Code is one), and the factory that joins many harnessed agents into one process with checks between them. It lists the four factory rules that stop parallel agents from colliding, then surveys six automatic optimization methods for LLM systems (OPRO, MIPROv2, TextGrad, GEPA, AlphaEvolve, AutoResearch). A sponsored part shows that a built-in helpfulness judge can rate an off-topic answer above a correct one.

## Key takeaways

- Four rules for running several coding agents on one repo: one git worktree per agent, the agent that built a change never reviews it, merge approved branches one at a time and rerun tests on the combined code, and keep a run record per ticket.
- Agents grading their own output tend to praise it, so the reviewer should sit outside every worktree, with no edit tools and its own evidence.
- All six optimizers share one skeleton: an LLM proposes a change to text (prompt, code, training script), an evaluator scores it, and the best changes are kept; they differ in what they edit and how much feedback they read.
- GEPA reads full execution traces and keeps a Pareto set of candidates, reaching a working prompt in far fewer rollouts than RL; MIPROv2 searches instruction wording and few-shot demos together with Bayesian search.
- TextGrad passes natural-language criticism backward through a pipeline graph but gets unstable past three or four nodes; AlphaEvolve and AutoResearch only fit problems a machine can score.
- Generic judges (helpfulness) don't check scope: add a scope evaluator such as "on-topic compliance" and keep the failing runs as a regression test.

## Links

- [Anatomy of an AI software factory](https://www.dailydoseofds.com/p/anatomy-of-an-ai-software-factory/) — The full breakdown of the factory layer, following one ticket from spec to merge; filed separately on 2026-12-07. (not read: from issue text)
- [6 automatic optimization methods for LLM systems (LLMOps crash course part 1)](https://www.dailydoseofds.com/llmops-crash-course-part-1/) — The page the optimization-methods section links to, part of the authors' LLMOps course. (not read: from issue text)
- [How to beat GRPO without touching model weights (GEPA)](https://www.dailydoseofds.com/p/how-to-beat-grpo-without-touching-model-weights/) — The authors' earlier deep dive on GEPA's trace-reading, Pareto-front prompt evolution. (not read: from issue text)
- [Reinforcement learning course, part 1](https://www.dailydoseofds.com/rl-course-part-1/) — Background on RL, linked when comparing GEPA's rollout count with RL. (not read: from issue text)

### Agent Engineering course

- [Part 1: First steps towards a production-ready agent with LangChain](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-1-with-implementation/) — Course part on a first production agent. (not read: from issue text)
- [Part 2: Middleware-driven context engineering in LangChain](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-2-with-implementation/) — Course part on managing context with middleware. (not read: from issue text)
- [Part 3: Agent harness with LangChain middleware](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-3-with-implementation/) — Course part on building the harness layer. (not read: from issue text)
- [Part 4: Planning and verification loops with LangGraph](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-4-with-implementation/) — Course part on plan and verify loops. (not read: from issue text)
- [Part 5: Multi-agent orchestration with LangGraph](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-5-with-implementation/) — Course part on coordinating several agents. (not read: from issue text)
- [Part 6: Durable agents with LangGraph and LangSmith](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-6-with-implementation/) — Course part on durable, resumable agents. (not read: from issue text)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent harness given as the example of the harness layer · area: ai-llm
- [DSPy](https://dspy.ai/) — Framework whose MIPROv2 optimizer tunes instructions and few-shot demos together · area: ai-llm
- [TextGrad](https://github.com/zou-group/textgrad) — Stanford library that backpropagates text feedback through LLM pipelines with a PyTorch-like API · area: ai-llm
- [GEPA](https://github.com/gepa-ai/gepa) — Reflective prompt optimizer that reads traces and keeps a Pareto set · area: ai-llm
- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's agent loop that edits a training script, runs a 5-minute experiment and keeps only improvements · area: ai-llm
- [LangGraph](https://www.langchain.com/langgraph) — Graph-based agent framework used in the sample agent and course · area: ai-llm
- [Amazon CloudWatch](https://aws.amazon.com/cloudwatch/) — AWS monitoring; the sponsor slot shows its agent evaluation IDE extension · area: observability

## Worth learning next

- Running parallel Claude Code sessions with git worktrees and a merge queue
- DSPy MIPROv2 and GEPA on a small eval set
- Scope and refusal evaluators for support agents

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/agent-loop-vs-harness-vs-factory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a276be79a9b19d5)
