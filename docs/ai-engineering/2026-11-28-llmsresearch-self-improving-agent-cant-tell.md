---
title: "Your Self-Improving Agent Can't Tell If It Improved"
source: "LLMs Research"
date: 2026-11-28
topic: ai-engineering
tags: [agent-evals, self-improving-agents, benchmarks, statistics]
link: "https://llmsresearch.substack.com/p/your-self-improving-agent-cant-tell"
gmail_thread: "1a2224c4ff67ab14"
---

## Summary

Reviews a large preprint audit ("The Resolution Hypothesis") of self-improving agent loops that evolve prompts, skills or harness code around a frozen model. Inside the loop, agents appeared to gain 7-9 points on Terminal-Bench, but re-scored with eight rollouts per task the real change ranged from +0.4 to -3.2. The core issue is measurement resolution: with one noisy rollout per task, selection is effectively a coin flip, and many published gains sit inside the noise or come from adapting to a grader's format quirks.

## Key takeaways

- With single pass/fail rollouts, selectors picked the better of two skills only ~50% of the time; regressions were 30.5% of candidates but 62.1% of accepted changes.
- Single-evaluation noise on Terminal-Bench is ~3.5-4 points; picking the best of 10 equally good candidates reports ~6 points of fake improvement (1.54 standard deviations).
- Across 171 results in nine papers, the median margin over the best baseline was 3.4 points, rarely averaged over runs and never with error bars; trusting 3.4 points needs ~23 runs per method on Terminal-Bench.
- Adding one sentence to the baseline prompt recovered a median 90% of large reported gains; fixing the grader dropped the median gain from 17.6 to 0.8 points.
- Evolved agents both gain and lose tasks, and most reliability gains raised cost per trial.
- What works: measure a noise floor first and require changes to beat it, use paired and repeated designs with bootstrap confidence intervals, or average many validation rollouts (16 rollouts lifted the best artifact from 64.8% to 72.7%).
- Questions to ask of any claimed improvement: how many runs, re-scored outside the loop, baseline-plus-one-sentence result, which tasks regressed, and cost per task.

## Links

- [The Resolution Hypothesis: Agent Evolution's Key Is Identifying Improvements](https://arxiv.org/abs/2611.23068) — The audit at the centre of the issue: argues that self-improving agents stall because noisy evaluation cannot tell good changes from bad ones, not because they fail to propose good ones, and that many published method rankings reflect run-to-run luck.
- [RSIHub: A Composable Framework for Agent-Evolution Methods](https://arxiv.org/abs/2610.32253) — An open-source framework for building and comparing agent-evolution methods on shared infrastructure; its best pass@1 gain was 13.5 points, but method rankings shifted across settings and gains did not always carry over to held-out tasks.
- [Beneath the Surface: What We Overlook When We Talk About Agent Evolution](https://arxiv.org/abs/2611.07624) — Shows that higher scores do not reliably mean better harnesses: evolved agents win some tasks and lose others, reliability gains often raise cost, and the top-scoring agent is not the best parent for further evolution; proposes preservation-aware evaluation and an EvoAudit method.
- [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972) — Constrains how an agent's prompts, tools, control flow and memory may be edited so the search overfits less; reports up to 6.0 points on the evolution split, up to 4.3 points across five out-of-distribution benchmarks and about 30% fewer policy tokens.
- [Self-Improvement Memory Enables Continual Recursive Self-Improvement](https://arxiv.org/abs/2611.18856) — Proposes SIM, which records the rationale, predicted and observed outcome and evaluation context of each harness edit; in paired coding runs it averages 2.36 points over harness-only continuation.
- [Self-Evolving Coding Agents via Harness-Policy Optimization](https://arxiv.org/abs/2610.22791) — Microsoft's Self-HPO alternates proposing new harness configurations from the agent's own failures with RL updates to the policy, lifting Qwen3.5-35B-A3B's average resolve rate on three coding benchmarks from 57.8% to 64.8%.

## Packages and tools

- [GEPA](https://github.com/gepa-ai/gepa) — Reflective prompt-evolution optimizer for LLM systems; its built-in selector picked the better skill only 48.6% of the time in the audit. · area: ai-llm
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — Minimal coding-agent harness; RSIHub's largest gain was evolving it on Terminal-Bench 2 from 56.2 to 69.7, from a single run. · area: ai-llm
- [Terminal-Bench](https://github.com/laude-institute/terminal-bench) — Benchmark of terminal tasks for AI agents; single-evaluation noise on it is about 3.5-4 points, and one task on version 2 is worth 1.12 points. · area: testing

## Worth learning next

- Building an eval harness for an LLM feature with repeated runs, paired comparisons and confidence intervals.
- Variance-aware A/B testing of prompt changes before shipping them.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/your-self-improving-agent-cant-tell
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2224c4ff67ab14)
