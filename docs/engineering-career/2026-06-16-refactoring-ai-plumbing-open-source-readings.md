---
title: "AI plumbing, open source, and weekly readings!"
source: "Refactoring"
date: 2026-06-16
topic: engineering-career
tags: [workflow-orchestration, open-source, ai-workflows, code-review, domain-expertise]
link: "https://refactoring.fm/p/ai-plumbing-open-source-and-weekly"
gmail_thread: "19ecf5c48113c8fb"
---

## Summary

Luca Rossi's Monday Ideas #212 makes two points and shares three readings. First, recurring AI workflows should keep deterministic plumbing (scheduling, routing, retries, validation, state) in ordinary orchestration code and give the AI only the ambiguous parts. Second, AI is overwhelming open-source maintainers: Chris Lattner notes contributions got cheap but review did not, and Ladybird has stopped accepting public PRs. The readings cover domain expertise as the lasting moat, coding becoming the least interesting part of the job, and Ladybird's new contribution model.

## Key takeaways

- Hybrid pattern for recurring AI work: orchestration owns the skeleton (when a run starts, each step's inputs and outputs, failure recovery, what humans can inspect); the model owns classification, summarisation, judgment calls and readable updates. Use agents to discover a workflow, then extract the stable steps into code.
- Reasons to pull plumbing out of the agent: you need to know which step failed, what it saw, whether it retried and what state it left; and tokens spent on routing and scheduling are wasted.
- AI shifts cost from contributor to reviewer: patches are cheap to produce but just as expensive to review, so maintainers get swamped and newcomers lose the mentoring that open-source patches used to provide.
- Ladybird moved to maintainer-only code changes because patch size no longer signals effort or good faith.
- Licensing gets murky when agents can rewrite proprietary tools or translate GPL code into permissively licensed look-alikes; Lattner's optimistic read is that weaker secrecy moats push companies toward open communities and faster innovation.
- Domain expertise stays scarce: AI makes code cheaper, not knowing what "correct" means for the business.

## Links

- [How to Orchestrate AI Workflows (Refactoring)](https://refactoring.fm/p/how-to-orchestrate-ai-workflows) — Luca's full piece on splitting deterministic orchestration from AI steps. (not read: fetch limit)
- [Chris Lattner on AI and open source (video interview)](https://www.youtube.com/watch?v=PLQs_hHTzSk) — The Refactoring conversation in which Lattner discusses maintainers being overrun and IP questions. (not read: failed)
- [Domain Expertise Has Always Been the Real Moat](https://brethorsting.com/blog/2026/05/domain-expertise-has-always-been-the-real-moat/) — Aaron Brethorst argues the best engineers build a mental model of the domain rather than translating tickets, and that this stays valuable as code gets cheap. (not read: fetch limit)
- [What Happens When the Coding Becomes the Least Interesting Part of the Work](https://obie.medium.com/what-happens-when-the-coding-becomes-the-least-interesting-part-of-the-work-ab10c213c660) — Obie Fernandez on agents forcing senior thinking (intent, trade-offs, judgment) to be made explicit. (not read: fetch limit)
- [Changing How We Develop Ladybird](https://ladybird.org/posts/changing-how-we-develop-ladybird/) — Andreas Kling explains why the browser project stopped taking public pull requests. (not read: fetch limit)

## Packages and tools

- [Tolaria](http://tolaria.md/) — Luca's open-source notes app, used as the testbed for his AI workflows. · area: utilities
- [Ladybird](https://ladybird.org/) — Independent open-source web browser now using maintainer-only code changes. · area: frontend-ui

## Worth learning next

- Take one recurring agent job (for example a daily triage) and move its scheduling, retries and state into a small Node.js worker or queue, leaving only the judgment step to the LLM.
- Read about workflow engines (Temporal, step functions) as the "deterministic skeleton" for AI steps.

## Source

- Issue on the web: https://refactoring.fm/p/ai-plumbing-open-source-and-weekly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecf5c48113c8fb)
