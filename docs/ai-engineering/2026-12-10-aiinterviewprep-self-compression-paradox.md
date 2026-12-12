---
title: "AI Agent Engineering Interview #67 - The Self-Compression Paradox"
source: "AI Interview Prep"
date: 2026-12-10
topic: ai-engineering
tags: [agents, context-engineering, reinforcement-learning, evaluation]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-67"
gmail_thread: "1a25fd49286a759a"
---

## Summary
An interview question about training a dedicated context-compression model for an agent when no gold summaries exist. The recommended setup is outcome-based RL: let the agent hit its context budget, compress its own history, keep working, and reward task success. The summary is judged only by whether the agent could still finish the job. The catch is that when one model both writes and reads the summaries, a higher success rate doesn't tell you what improved.

## Key takeaways
- Distilling summaries from a frontier model and scoring them with ROUGE copies a teacher's guesses. A summary can score well and still drop the one constraint that matters.
- Success-only rewards invite reward hacking: the model stops compressing. Add a compression-ratio or peak-token penalty.
- When summarizer and actor share weights, gains could come from better summaries, better reading of its own summaries, or simply better task skill.
- Use a 2x2 swap ablation (base or trained summarizer, base or trained actor) to separate the effects. If the gains only show up with the trained actor, the model has learned a private dialect.
- Compare against no compression and against cheap observation masking, and track steps per task so shorter prompts don't hide extra rework.

## Links

### Related papers (from the author's comment on the post)

- [CompactionRL: Reinforcement Learning with Context Compaction for Long-Horizon Agents](https://arxiv.org/abs/2607.05378) — Trains long-horizon agents with RL to do the task and write their own context summaries together, so they keep working under compressed context. GLM-4.5-Air reached 66.4% on SWE-bench Verified and 26.2% on Terminal-Bench 2.0, 6.6 and 4.9 points above the base model using inference-time compaction.
- [RECAP: Training Long-horizon LLM Agents with Context Compaction](https://arxiv.org/abs/2611.31258) — An RL framework that rewards summaries for leading the agent to act as it would with the full history. On Qwen3.5-4B it beat RL with task reward alone by 4.6 points on BrowseComp-plus and 4.3 on SWE-bench Verified.
- [The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management](https://arxiv.org/abs/2508.21433) — Compares plain observation masking with LLM summarisation for software-engineering agents whose context keeps growing, and adds a hybrid of the two. Masking roughly halves cost against an unmanaged agent while solving about as many tasks as summarisation, and the hybrid cuts cost further.
- [ACON: Optimizing Context Compression for Long-horizon LLM Agents](https://arxiv.org/abs/2510.00615) — Improves natural-language compression guidelines by analysing where the agent failed, then distils the tuned compressor into smaller models without touching the base model. On AppWorld, OfficeBench and multi-objective QA it cut peak tokens by 26 to 54% while raising success, and helped smaller models by up to 46%.

## Worth learning next
- Context compaction and observation masking strategies for long-running agents
- Ablation design for evaluating LLM systems

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-67
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25fd49286a759a)
