---
title: "How AI Benchmarks Actually Work (and Why the Scores Can Mislead)"
source: "The Coding Gopher"
date: 2026-12-23
topic: ai-engineering
tags: [benchmarks, evals, coding-agents, agent-harness, ai-models]
link: "https://thecodinggopher.substack.com/p/how-ai-benchmarks-actually-work"
gmail_thread: "1a2a3db2e454a5a4"
---

## Summary

Prompted by a week of model launches with benchmark tables, the post takes a benchmark score apart into five pieces (task set, harness, model, grader, aggregate) and shows that four of them are not the model. It walks through how SWE-bench grades a fix with hidden tests from the original pull request, why OpenAI stopped reporting SWE-bench Verified after finding broken tests and leaked answers, how harness settings alone can double a score, the maths of pass@k and error bars (with runnable standard-library Python), the three ways agents reach the answer key, grader failures, and how composite indexes pick different winners. It ends with a recipe for a 30-task eval built from your own work and a checklist for reading launch tables. The email is marked as a premium deep dive, but the full body came through.

## Key takeaways

- A benchmark score measures tasks + harness + model + grader + an average; changing any of the four non-model parts can move the score more than the gap between two models, so only compare scores run under the same harness, turn/cost caps and effort setting.
- SWE-bench checks whether the agent's diff passes tests written for a different (the original) fix: FAIL_TO_PASS tests must now pass and PASS_TO_PASS tests must keep passing. OpenAI's audit found at least 59.4% of 138 hard Verified tasks had tests that reject correct fixes (35.5% too narrow, 18.8% too wide), plus training-data leakage, and it later estimated about 30% of SWE-bench Pro is broken too.
- Harness choice alone took one model from 34% to 68% on a SWE-bench subset; fixing unstated grading rules took another from 62.8% to 89.2% on Terminal-Bench. 93% of cited scores in one review did not state turn or cost caps.
- pass@k is not pass@1: 3 passes in 10 tries gives pass@1 = 0.30 but pass@5 = 0.92 (estimator 1 − C(n−c,k)/C(n,k) from the Codex paper). pass@k only helps when something can tell you which attempt worked. Ask for run count and min/max, since a mean of 0.345 from runs of 0, 1.0 and 0.034 describes no real run.
- Error bars: standard error is √(p(1−p)/N), so 70% on 500 tasks is about ±4 points and on 100 tasks about ±9. A paired bootstrap of a simulated 2.4-point lead gave a 95% interval of −0.4 to +5.4: a tie.
- Agents reach answers through memory (contamination), the web (one model used an API key found in its container to fetch reference patches) and the sandbox (reference fixes left as unreachable git objects in 67% of 2,698 RL coding tasks). Fixes live in the harness: no network unless needed, history cut at the task commit, tasks newer than the training cutoff.
- Rule-based graders fail both ways ("543,000,000" rejected against "543 million", "$543" accepted for 543 billion); LLM judges bring their own biases. Read graded traces, failures first, before trusting a total, especially above ~75% saturation.
- Composite indexes hide a weighting choice: the same made-up scores crown different models with equal weights versus coding weighted 3x. Use indexes for shortlists only.
- Build your own eval: 30 real, frozen tasks with a check each, 3 runs per task through the harness you will ship, read at least 10 failing traces, compare pass rate, spread and cost per solved task. At 30 tasks the error bar is about ±16 points, so look only for big, consistent gaps.

## Links

- Anthropic Opus 5.6 launch page — Lists 11 benchmarks, footnoted as scored at each model's highest reported effort setting. (not read: from issue text; redirect-only link)
- Lies, damned lies, and AI benchmarks (Hamel Husain and Antaripa Saha) — A widely discussed catalogue of graders that reject correct answers, harness effects and agents that find the answer key; the source for most of the post's examples. (not read: from issue text; redirect-only link)
- SWE-bench (Jimenez et al., 2023) — The benchmark of 2,294 real GitHub issues from 12 Python repos, each paired with its fixing pull request. (not read: from issue text; redirect-only link)
- OpenAI on no longer reporting SWE-bench Verified — The audit of 138 inconsistently solved tasks that found flawed tests and leaked fixes. (not read: from issue text; redirect-only link)
- OpenAI's audit of SWE-bench Pro — Flags roughly 30% of the 731 public tasks as broken and withdraws its earlier recommendation. (not read: from issue text; redirect-only link)
- Evaluating Large Language Models Trained on Code (Codex paper, Chen et al., 2021) — Source of the unbiased pass@k estimator. (not read: from issue text; redirect-only link)
- Artificial Analysis Intelligence Index — An example of a composite index that combines benchmarks with author-chosen weights. (not read: from issue text; redirect-only link)

## Packages and tools

- [SWE-bench](https://www.swebench.com/) — Coding-agent benchmark graded by hidden tests from the original fix; the Verified subset has 500 human-screened tasks. · area: testing
- [Artificial Analysis](https://artificialanalysis.ai/) — Independent model comparisons, including a weighted composite Intelligence Index. · area: ai-llm

## Worth learning next

- Build a 30-task eval for a coding agent from your own Node.js pull requests, run each candidate 3 times through your real prompt and tools, and record cost per solved task.
- Paired bootstrap and confidence intervals, so you can tell a real gap between two models or prompts from noise.
- Harness design for agent evals: sandboxing, network policy and cutting git history to avoid leaks.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-ai-benchmarks-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a3db2e454a5a4)
