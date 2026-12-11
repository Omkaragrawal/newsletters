---
title: "How to Build Better Software with Spec-Driven Development"
source: "Engineering Leadership"
date: 2026-10-15
topic: llm-usage
tags: [spec-driven-development, ai-assisted-development, prompting, engineering-practices]
link: "https://newsletter.eng-leadership.com/p/how-to-build-better-software-with"
---

## Summary

Gregor Ojstersek argues that fast AI code generation only helps when requirements and architecture are clear, and that spec-driven development (SDD) moves effort from fixing generated code to thinking up front. He contrasts a light workflow used by a Codex tech lead at OpenAI (draft a spec, get peer review, prompt the model from it, review the output) with a seven-step process from Larridin's team. The free part of the email covers the first three steps: a throwaway spike to answer the riskiest unknowns, promoting that spike to an annotated reference implementation, and writing the smallest spec that is unambiguous. The remaining steps (test plan before implementation plan, implementing, verifying, and when to skip SDD) are behind the paywall, so this note covers only the free part.

## Key takeaways

- A clear spec lets a cheaper model do the implementation; some teams write the spec with a stronger model and build with a lighter one to control token cost.
- For small, low-risk work a short spec, a peer review and one prompt are enough; heavier process is for complex or uncertain projects.
- Start with a spike whose only job is to answer "does this work?", such as measuring the hot path of an API, and stop as soon as you have the answer.
- Keep the spike in the repo as a reference implementation and annotate what it proves and where it cuts corners, or the model will copy the flaws too.
- A working example steers a model better than pages of prose, because it stops the model guessing.
- Have the model restate the task, list its assumptions and flag ambiguities; write down "obvious" decisions, since they are not obvious to the model.

## Worth learning next

- Try SDD on a small Node.js service change: spike the risky part, write a one-page spec, then compare the generated code with a prompt-only attempt.
- Look at writing a test plan before the implementation plan so the AI-generated code has acceptance checks from the start.
