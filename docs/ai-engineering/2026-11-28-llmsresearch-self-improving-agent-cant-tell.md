---
title: "Your Self-Improving Agent Can't Tell If It Improved"
source: "LLMs Research"
date: 2026-11-28
topic: ai-engineering
tags: [agent-evals, self-improving-agents, benchmarks, statistics]
link: "https://llmsresearch.substack.com/p/your-self-improving-agent-cant-tell"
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

## Worth learning next

- Building an eval harness for an LLM feature with repeated runs, paired comparisons and confidence intervals.
- Variance-aware A/B testing of prompt changes before shipping them.
