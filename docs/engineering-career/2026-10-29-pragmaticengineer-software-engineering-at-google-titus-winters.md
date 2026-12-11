---
title: "Software engineering at Google & CS education with Titus Winters"
source: "The Pragmatic Engineer"
date: 2026-10-29
topic: engineering-career
tags: [refactoring, code-review, testing, engineering-culture, developer-productivity]
link: "https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and"
---

## Summary

This podcast write-up with Titus Winters, lead author of "Software Engineering at Google", covers how a small Google team refactored a 250M-line C++ codebase without LLMs, why Google made automated tests mandatory, and how its readability review program worked at scale. Titus also discusses AI's mixed effect on productivity (more code and more outages but flat feature output) and argues that the undergraduate CS curriculum is badly outdated. It ends with advice for new engineers on using AI as a tool and standing out through deep, unusual projects.

## Key takeaways

- Large-scale refactoring recipe: parse every build target to an AST (via MapReduce), match exact call patterns, generate edits, let old and new APIs coexist, shard edits by directory, block reintroduction of the old pattern, then delete the old API.
- Google mandated a test with every change after Search fell to quarterly releases; test coverage later restored the cadence.
- Code review needs an owner (domain knowledge) and a readability-certified reviewer (language expertise); the readability program trained 10,000+ engineers at a time.
- "Fear is not an acceptable basis for engineering": if valuable changes can't be made safely, the codebase is unsustainable, so invest in safety nets.
- Engineers Titus talks to report code output up sharply, outages up about 30%, and features shipped flat; the bigger value of AI is enabling projects that were previously too ambitious.
- Testing and verification matter more than ever for new grads but are largely missing from CS curricula; grading prompts and tests may teach more than grading code.
- Treat AI as a tool you direct ("Andrew's axe"), and stand out by going deep on a passion project rather than chasing the same trends as everyone else.

## Worth learning next

- Codemods and AST-based refactoring for JavaScript/TypeScript (jscodeshift, ts-morph) with expand-contract API migration.
- Building safety nets for fearless change: CI test gates, feature flags and canary deploys on Kubernetes.
