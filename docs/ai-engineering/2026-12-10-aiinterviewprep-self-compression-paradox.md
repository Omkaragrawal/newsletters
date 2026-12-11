---
title: "AI Agent Engineering Interview #67 - The Self-Compression Paradox"
source: "AI Interview Prep"
date: 2026-12-10
topic: ai-engineering
tags: [agents, context-engineering, reinforcement-learning, evaluation]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-67"
---

## Summary
An interview question about training a dedicated context-compression model for an agent when no gold summaries exist. The recommended setup is outcome-based RL: let the agent hit its context budget, compress its own history, keep working, and reward task success. The summary is judged only by whether the agent could still finish the job. The catch is that when one model both writes and reads the summaries, a higher success rate doesn't tell you what improved.

## Key takeaways
- Distilling summaries from a frontier model and scoring them with ROUGE copies a teacher's guesses. A summary can score well and still drop the one constraint that matters.
- Success-only rewards invite reward hacking: the model stops compressing. Add a compression-ratio or peak-token penalty.
- When summarizer and actor share weights, gains could come from better summaries, better reading of its own summaries, or simply better task skill.
- Use a 2x2 swap ablation (base or trained summarizer, base or trained actor) to separate the effects. If the gains only show up with the trained actor, the model has learned a private dialect.
- Compare against no compression and against cheap observation masking, and track steps per task so shorter prompts don't hide extra rework.

## Worth learning next
- Context compaction and observation masking strategies for long-running agents
- Ablation design for evaluating LLM systems
