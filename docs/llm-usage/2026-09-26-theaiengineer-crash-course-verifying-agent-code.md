---
title: "A Crash Course in Verifying Agent Code"
source: "The AI Engineer"
date: 2026-09-26
topic: llm-usage
tags: [ai-code-review, coding-agents, security, sast, authorization]
link: "https://theaiengineer.substack.com/p/a-crash-course-in-verifying-agent"
gmail_thread: "1a0db0be35e40f98"
---

## Summary

A lesson (sponsored by Sonar) on why AI-written code moved the bottleneck from writing to trusting: Google reports about 75% of new code is AI-generated but only about 10% engineering velocity gain, because review, testing and deployment did not speed up. It frames verification as two choices, when you check (before the agent writes, in the pull request, or a deep pass afterwards) and which class of flaw you hunt (pattern-shaped vs intent-shaped). The second half maps Sonar's three products to those moments; its efficacy figures are vendor claims.

## Key takeaways

- SAST and SCA catch pattern-shaped flaws (injection, unsafe data flow, secrets, known-CVE dependencies) quickly and repeatably, but are blind to intent-shaped ones: an endpoint that lets any logged-in user read any invoice by changing the ID is syntactically perfect and still wrong.
- Intent-based classes to check deliberately: insecure direct object references, privilege escalation, workflow bypass, missing rate limits, session fixation.
- A security gate must give the same answer twice; naive "find vulnerabilities" LLM prompts reportedly vary from 2-3 to 60 issues on the same codebase run to run, so use fixed playbooks or eval-style fixed sets.
- Verification has to run alongside continuous generation: constraints and project context before the agent writes, checks as code appears, deeper project-wide passes after; earlier is cheaper but harder to measure.
- Keep scanners, pentests and human review; agentic checks add coverage, they do not replace any of them.
- Treat vendor numbers (92% fewer issues, 36% fewer tokens) as hypotheses and pilot on your own repo.

## Links

- [A Crash Course in Verifying Agent Code](https://theaiengineer.substack.com/p/a-crash-course-in-verifying-agent) — The lesson itself; its links to the course index, related lessons (agentic testing, what is an AI agent, the 2026 agents stack) and Sonar product pages were tracking redirects that could not be resolved.

## Packages and tools

- [SonarQube Cloud](https://www.sonarsource.com/products/sonarcloud/) — Static analysis platform; the sponsor's Hunter Agent, Vortex and Gitar products build on it. · area: security

## Worth learning next

- Writing authorization tests for object-level access (IDOR) in a Node.js API.
- Giving coding agents project rules and constraints up front (CLAUDE.md, lint rules) to prevent defects rather than catch them.

## Source

- Issue on the web: https://theaiengineer.substack.com/p/a-crash-course-in-verifying-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0db0be35e40f98)
