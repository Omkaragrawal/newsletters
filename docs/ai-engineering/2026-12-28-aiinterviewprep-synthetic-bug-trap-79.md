---
title: "AI Agent Engineering Interview #79 - The Synthetic Bug Trap"
source: "AI Interview Prep"
date: 2026-12-28
topic: ai-engineering
tags: [synthetic-data, reinforcement-learning, coding-agents, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-79"
gmail_thread: "1a2bc01ee9b856e8"
---

## Summary

A shorter, revised take on the synthetic-bug interview question (first filed as #22): only 10% of real GitHub PRs survive as coding tasks, and a teammate proposes injecting bugs into healthy repos for 50,000 cheap tasks. The answer explains what injected bugs lose and three checks to run before spending the training budget, and adds PR mirroring as a middle path from SWE-smith's experiments.

## Key takeaways

- Task count is a vanity metric: keep scarce real tasks as the held-out exam and scale only the synthetic bug types that raise that score.
- Passing tests prove code is broken, not that it is broken the way real software breaks: injected bugs tend to be one small edit in one function, while real ones span files and come from wrong assumptions.
- Diversity is smaller than it looks: SWE-smith's 50K tasks came from 128 repos, about 390 per repo, not 50K independent lessons; LLM-written issue text that saw the diff can leak the fix.
- Before scaling, compare the shape (files touched, lines changed, issue detail) with real PR tasks, check the current model's solve rate per bug type (near 0% or 100% teaches little), and run matched-budget pilot ablations scored on real issues from unseen repos.
- PR mirroring, which recreates bugs from real PRs inside a repo that already runs, was the strongest training source in SWE-smith's experiments.

## Links

- [AI Agent Engineering Interview #79](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-79) — The post itself; it has no outbound links. (not read: from issue text)
- [AI Agent Engineering Interview #22 - The Synthetic Bug Trap](../ai-engineering/2026-10-11-aiinterviewprep-synthetic-bug-trap.md) — The earlier, longer version of this question, filed before.

## Packages and tools

- [SWE-smith](https://github.com/SWE-bench/SWE-smith) — Toolkit for generating software-engineering training tasks by injecting bugs into repos; source of the 50K-task and PR-mirroring results. · area: ai-llm

## Worth learning next

- Mutation testing (Stryker for JavaScript) to see how injected faults differ from real defects in your own codebase.
- Designing held-out evaluation sets from real incidents or PRs for any agent you train or tune.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-79
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bc01ee9b856e8)
