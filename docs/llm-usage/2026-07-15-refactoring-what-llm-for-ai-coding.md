---
title: "What LLM should you use for AI coding?"
source: "Refactoring"
date: 2026-07-15
topic: llm-usage
tags: [model-selection, model-routing, llm-costs, evals, coding-agents]
link: "https://refactoring.fm/p/what-llm-should-you-use-for-ai-coding"
gmail_thread: "19f649b504426a5b"
---

## Summary

Luca Rossi works from first principles on choosing an LLM for coding, aiming for a mental model that outlasts the next release. He frames the choice as frontier models, large open-weights models hosted in the cloud, or small self-hosted ones, judged on accuracy, speed and cost, which interact rather than being independent. The post then argues public benchmarks are not enough, lays out a maturity path for evaluating models up to your own eval, recommends routing tasks by difficulty, and says self-hosting almost never pays. The email is cut at the paywall after the first section; a webinar promo opens it.

## Key takeaways

- Judge models on three linked dimensions: accuracy (how often it gets the task right), speed (tokens per second) and cost (price per million tokens times the tokens actually used); higher accuracy can mean fewer round trips and fewer tokens, and lowering reasoning effort trades accuracy for speed.
- Accuracy and cost aren't linear: a model about 80% as accurate as the top frontier one can cost about a tenth (GLM 5.2 and Grok 4.5 are cited), so frontier accuracy is often more than a task needs.
- A faster, less accurate model can finish cheaper overall by iterating quickly on its mistakes; Convex's founder put it as 80% correct code in 2 seconds beats 95% in 2 minutes, because developers keep their train of thought.
- Don't pay frontier prices for every task: route easy tasks to cheap, fast models and keep frontier ones for hard work; cloud-hosted cheap models usually beat self-hosted hardware.
- Public leaderboards are unreliable for your situation; your codebase's discipline sets the floor for how well any model does, and the eventual goal is your own eval (paywalled detail).

## Links

- [Tolaria on GitHub](https://github.com/refactoringhq/tolaria) — The author's open-source tool around which he describes his AI workflows. (not read: fetch limit)
- Antirez's DwarfStar (for running DeepSeek 4 Flash locally), Jamie Turner's remarks on fast feedback loops at Convex, the author's monthly recaps and the Augment Code webinar sign-up are linked only through redirects. (not read: failed)

## Packages and tools

- [Tolaria](https://github.com/refactoringhq/tolaria) — Refactoring's open-source AI workflow tool. · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — API gateway for hosted open-weights models such as GLM 5.2. · area: ai-llm
- [Convex](https://www.convex.dev/) — Backend platform whose founder argues for fast feedback loops over perfect output. · area: databases-orms

## Worth learning next

- Build a small eval of 20 to 30 real tasks from your own repo to compare a frontier model with a cheaper open-weights model on accuracy, time and cost.
- Design a simple routing rule in your coding agent setup (cheap model for edits and lookups, frontier for planning and debugging).

## Source

- Issue on the web: https://refactoring.fm/p/what-llm-should-you-use-for-ai-coding
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f649b504426a5b)
