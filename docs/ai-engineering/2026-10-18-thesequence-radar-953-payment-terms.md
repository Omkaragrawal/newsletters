---
title: "The Sequence Radar - Issue #953: Last Week in AI: The Future Has Payment Terms"
source: "TheSequence"
date: 2026-10-18
topic: ai-engineering
tags: [digest, agent-harness, ai-code-review, open-models, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-953-last"
---

## Summary

TheSequence's weekly radar pairs a business editorial (AI revenue models, CoreWeave's financing scare, Character.AI's Chapter 11) with a research and releases section that is the useful part for engineers. Several papers treat the agent harness as the thing to optimise: Google's Harness^2 refines harnesses recursively without ground-truth verifiers, Cortex keeps a coding-agent skill or rule only after measured gains, and Microsoft's ActiveSaddler co-evolves the training curriculum. A new secure-code benchmark finds that agents asked only for functionality rarely produce secure code. Releases include Meta's Muse Wonder and open-weight Muse Spark Open, and two "decision models" (Jev 1.14 and Liquid's d1-ultra) that return calibrated probabilities instead of generating tokens.

## Key takeaways

- Secure-code benchmark (450 tasks from 150 real vulnerabilities, 7 languages, 24 CWEs): agents passed 73.6 to 91.3% of tasks functionally, but the best was both functional and secure on only 25.1%. Ask for security explicitly and review for it.
- Cortex's approach to agent skills and rules: harvest replayable tasks from real sessions, add one candidate at a time, keep it only if multi-run sweeps show a net gain with no regression on protected tasks, and prune with the same test. It rejected all 20 placebo and 5 harmful candidates.
- Curriculum matters for harness optimisation: revisiting recurring failure patterns raised Pass@1 by 4.4 points on GAIA2 and 7.5 on Terminal-Bench 2.0 over a fixed scenario order.
- Decision models are becoming a product category: d1-ultra scores yes/no, multiple-choice and scale questions over text and images in one forward pass at $0.042 per million input tokens.
- Muse Wonder is priced at $4/$20 per million input/output tokens with a 1M context; Muse Spark Open (816B total, 42B active) runs on two Mac Studios via MLX and on several hosted providers under a limited-commercial licence.
- Training GUI agents with RL in mocked apps transferred to the real app (28.8% to 48.1% success in one ticketing case).

## Worth learning next

- Measuring whether a CLAUDE.md rule or agent skill actually helps, using replayable tasks
- Prompting and review practices for secure code from coding agents (CWE-focused checks)
