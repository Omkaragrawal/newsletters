---
title: "The Evolution of Software Engineering Productivity"
source: "Engineering Leadership"
date: 2026-03-01
topic: engineering-career
tags: [developer-productivity, ai-coding, career-growth, code-review, engineering-leadership]
link: "https://newsletter.eng-leadership.com/p/the-evolution-of-software-engineering"
gmail_thread: "19caa8329c32117e"
---

## Summary

Guest post by Francisco Manuel Soto Ramírez, an SDE at Amazon, tracing how the bottleneck in software work has moved over the decades: from scarce machine time (punch cards, day-long feedback loops), to writing logic from a blank page (syntax fluency, memorised APIs), to fragmented attention (chat tools and context switching), and now to verifying and directing AI-generated code. Each shift changed what a "productive engineer" looks like. The piece closes with three practical strategies for the AI era: manage context through contracts, let agents iterate in sandboxes until checks pass, and automate the paperwork side of knowledge work.

## Key takeaways

- The constraint has moved from writing code to trusting it: generating code is nearly free, reading and verifying it is expensive, so senior value now lies in "taste" (maintainable, extensible code) and in knowing exactly what to ask for.
- Code review began as a way to protect expensive machine time with cheap human time; the roles have now flipped, so spend machine time (linters, tests, agent loops) to protect scarce human attention.
- Give AI contracts, not intent: define data structures, schemas and flows first, review those, then let the model generate the skeleton against them. Models are poor at guessing intent but good at following contracts.
- Run agents in their own container with a feedback loop (compile, lint, unit tests) and only review code that already passes, which sharply cuts the volume humans must read.
- Two traps: refusing to adopt AI workflows out of craft pride, and trusting AI output like a PR already reviewed by two teammates.
- Push "bureaucracy" (meeting notes, action items, doc updates) to LLMs so attention goes to architecture and high-impact choices; humans cannot review fifty PRs an hour, so review behaviour, not syntax.

## Worth learning next

- Set up an agent loop for a Node.js service: a container where a coding agent must pass `tsc`, ESLint and the test suite before a PR reaches you.
- Contract-first design (OpenAPI or JSON Schema, TypeScript types) as the input you hand to a coding agent.
- How system prompts, memory and context windows work in the tools you use daily.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/the-evolution-of-software-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19caa8329c32117e)
