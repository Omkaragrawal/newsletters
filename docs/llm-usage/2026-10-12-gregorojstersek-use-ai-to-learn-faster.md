---
title: "How to Use AI to Learn Faster"
source: "Engineering Leadership"
date: 2026-10-12
topic: llm-usage
tags: [claude-code, learning, prompt-engineering, ai-assisted-coding]
link: "https://newsletter.eng-leadership.com/p/how-to-use-ai-to-learn-faster"
---

## Summary

An adapted chapter from Gregor Ojstersek's book "The Multiplier Mindset" on using AI as a learning accelerator rather than a code generator. It sorts engineers into refusers, overreliers and multipliers, then gives concrete workflows and prompts for onboarding to a codebase, picking up a new language or framework, learning by building, and using an LLM as a thinking partner.

## Key takeaways

- Aim to be a "multiplier": delegate busywork, not judgment; overreliers push the cost of unchecked AI output onto reviewers.
- Codebase onboarding in four steps: read or generate CLAUDE.md/AGENTS.md (`/init`, ideally with a stronger model), map the architecture with file-cited claims and a Mermaid dependency diagram, identify the testing strategy and fastest local confidence loop, then get a repo-justified setup checklist ending in a smoke test.
- Constrain onboarding prompts: no edits, read docs (README, ADRs, CONTRIBUTING) before code, cite exact files as evidence.
- Learn a new stack by mapping from what you know ("I know FastAPI; show routing, DI, validation, DB access and errors in Spring Boot").
- Learn by building one part at a time in plan mode; ask why the structure differs from your familiar stack, and ask for reviews "as an experienced X engineer" on what works but isn't idiomatic.
- Use the LLM to stress-test specs and ADRs, rehearse difficult conversations, and review writing, applying edits by hand so you keep your own voice.

## Worth learning next

- Writing a good CLAUDE.md / AGENTS.md for a Node.js backend repo.
- Using plan mode to learn a second backend stack (e.g. Go or Spring Boot) through a small project.
