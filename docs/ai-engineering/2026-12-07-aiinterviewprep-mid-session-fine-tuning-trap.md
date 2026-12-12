---
title: "AI Agent Engineering Interview #64 - The Mid-Session Fine-Tuning Trap"
source: "AI Interview Prep"
date: 2026-12-07
topic: ai-engineering
tags: [agents, agent-memory, fine-tuning, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-64"
gmail_thread: "1a24fc5f8db860e9"
---

## Summary

An interview-style question on where a user's mid-session correction to an agent should live: the context window, a persistent memory file, the harness/system prompt, or model weights. The answer is a "ladder": keep lessons in the fastest, narrowest layer that works and promote them to slower, wider layers only with evidence.

## Key takeaways

- Fine-tuning on one user's correction is wrong: slow, risks forgetting, affects every user and is hard to undo.
- Layers map to human memory: context = working memory (instant, gone after session), memory file = notebook (persists, editable, deletable), weights = genes (slow, global, nearly irreversible).
- Ladder: context for one-offs; memory file when it recurs or the user says "always" (scoped per user, with provenance, auditable and reversible); harness/system prompt when many users hit it (ship behind evals); weights only for stable population-level patterns, with a regression suite.
- Use an explicit promotion policy (recurrence, scope, verified outcomes) and think in blast radius: one turn, one user, or everyone.
- Memory itself needs different update speeds: identity facts change rarely, feedback preferences update often and decay; one flat file turns into noise.

## Links

### Related papers (from the author's comment on the post)

- [Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) — Proposes CoALA, a framework from cognitive science and symbolic AI that describes a language agent by its modular memory, its structured set of actions and its decision loop. The authors use it to classify many existing agent systems and to point out next steps for building better ones.
- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — Borrows the operating-system idea of a memory hierarchy, paging data between fast and slow storage, to give a model a much larger effective context. MemGPT manages these tiers with interrupts and can work over documents far beyond the context window and keep state across multi-session chats.
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — An architecture where an LLM records experiences, reflects on them and retrieves them to plan, demonstrated with 25 agents in a Sims-like town. Ablations show observation, planning and reflection each contribute to believable behaviour.
- [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250) — A long-term memory mechanism that stores past interactions, updates them over time and models forgetting and reinforcement on the Ebbinghaus curve. A companion chatbot using it recalled relevant memories and adapted to the user's personality in real and simulated long conversations.

## Worth learning next

- Designing a scoped, auditable per-user memory store for an LLM feature.
- Prompt and harness changes gated by eval suites in CI.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-64
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24fc5f8db860e9)
