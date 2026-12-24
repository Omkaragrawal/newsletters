---
title: "How Do You Know That?"
source: "Kent Beck — Still Burning Podcast"
date: 2026-07-22
topic: engineering-career
tags: [testing, tdd, engineering-culture, accountability, ai-agents]
link: "https://newsletter.kentbeck.com/p/how-do-you-know-that"
gmail_thread: "19f8a2dbbd1f5464"
---

## Summary

A bonus episode of Kent Beck's podcast with his daughter Beth Andres-Beck, a software engineer who worked on DARPA Grand Challenge self-driving software and later on mobile teams. The conversation is less about what AI can do and more about what stays human: why engineers skip tests and how to get a team writing them, learning how you know things ("meta-intelligence"), why an agent has no drive of its own, and how taking humans out of the loop hides rather than removes accountability.

## Key takeaways

- People rarely skip tests out of laziness; there is usually a concrete blocker (no framework, no examples, no time). Ask what's stopping the behaviour before pushing for more of it.
- Design for testability first: code that is easy to reason about makes tests easy to add later, even if none exist yet.
- To build a testing habit as a manager, state the identity ("we're the team that writes tests") and, in code review, point out the missing test instead of the bug; each added test that catches a real bug reinforces the loop.
- The valuable test is the one that surprises you: predict red, see red, find a bug before production. A test that passes as expected teaches little.
- An agent has no drive of its own; the caring about quality comes from "us plus the genie", so the human still owns whether the work is good.
- Removing the human from the loop doesn't remove accountability, it hides who holds it; likewise calling a review system "objective" stops people scrutinising it and lets bias in.
- Systems do what you say, not what you mean: a 2008 self-driving rule to "relax constraints until unstuck" ended with the car relaxing "don't drive on sidewalks", the same specification gap people now hit with agents.

## Packages and tools

- [WorkOS](https://workos.com/) — Sponsor: enterprise auth infrastructure (SSO, SCIM, RBAC, audit logs) for B2B apps. · area: security
- [Augment Code](https://www.augmentcode.com/) — Sponsor: AI coding platform with a codebase-wide context engine for large repos. · area: ai-llm

## Worth learning next

- Testable design in Node.js: dependency injection and pure functions at the core, side effects at the edges.
- Specification gaming in agents and how to write constraints and guardrails that can't be "relaxed" away.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/how-do-you-know-that
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8a2dbbd1f5464)
