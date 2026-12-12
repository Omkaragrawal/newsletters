---
title: "How to Use AI to Learn Faster"
source: "Engineering Leadership"
date: 2026-10-12
topic: llm-usage
tags: [claude-code, learning, prompt-engineering, ai-assisted-coding]
link: "https://newsletter.eng-leadership.com/p/how-to-use-ai-to-learn-faster"
gmail_thread: "1a130132e670f0a4"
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

## Links

- [How to Use AI to Onboard Into a Codebase Faster](https://newsletter.eng-leadership.com/p/how-to-use-ai-to-onboard-into-a-codebase) — Guest post by Jeff Morhous that this chapter's onboarding section summarises: a four-step process of reading or generating CLAUDE.md, mapping the architecture, finding the test strategy and getting the app running. (not read: paywall)
- [Conway's law](https://en.wikipedia.org/wiki/Conway%27s_law) — Explains Melvin Conway's 1967 observation that the systems an organisation designs tend to mirror its communication structure.

## Packages and tools

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) — Coding agent whose /init command drafts a CLAUDE.md overview of a repo; plan mode is used for learning by building · area: ai-llm
- [Mermaid](https://mermaid.js.org/) — Text-based diagram format the onboarding prompt asks for to show module dependencies · area: utilities
- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework used as the known stack in the mapping prompt · area: web-frameworks
- [Spring Boot](https://spring.io/projects/spring-boot) — Java framework used as the new stack to learn by mapping from FastAPI · area: web-frameworks
- [React](https://react.dev/) — Known framework in the learn-by-building example · area: frontend-ui
- [Angular](https://angular.dev/) — Framework being learned by building a TODO app with AI as a tutor · area: frontend-ui

## Worth learning next

- Writing a good CLAUDE.md / AGENTS.md for a Node.js backend repo.
- Using plan mode to learn a second backend stack (e.g. Go or Spring Boot) through a small project.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-use-ai-to-learn-faster
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a130132e670f0a4)
