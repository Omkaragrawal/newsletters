---
title: "AI Agent Engineering Interview #23 - The Front-End Verification Trap"
source: "AI Interview Prep"
date: 2026-10-12
topic: ai-engineering
tags: [coding-agents, agent-evals, testing, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-23"
gmail_thread: "1a12f0a8da0164c8"
---

## Summary

An interview scenario: a coding agent fixes a front-end bug, all unit tests pass, but the UI is still broken. The answer is that the agent's verifier can't see what users see, so verification must move into a real browser, with pixels added only for bugs that are actually visual.

## Key takeaways

- Unit tests run against a simulated DOM and don't render CSS, layout, z-index or real clicks; an element can exist, pass assertions and still be hidden behind a modal.
- Make the agent write a Playwright reproduction first that fails before the fix and passes after (fail-to-pass), asserting visibility rather than presence; it doubles as a regression test.
- Visual checks (screenshot judged by a vision model or GUI agent) catch overlap and clipping but are slower, nondeterministic and can wrongly say "looks fine".
- Behaviour bugs (validation, state, routing) need only a text model plus Playwright and the accessibility tree; layout and styling bugs need pixels somewhere in the loop.
- A common split: a text-only model drives the edit loop and a vision model acts as the verification oracle.

## Links

- [AI Agent Engineering Interview #23 - The Front-End Verification Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-23) — The post itself; it has no outbound content links (it mentions a text-only model topping a front-end design leaderboard without naming or linking it).

## Packages and tools

- [playwright](https://www.npmjs.com/package/playwright) — Browser automation library the agent uses to write a fail-to-pass reproduction that asserts what the user actually sees. · area: testing

## Worth learning next

- Playwright end-to-end tests as a verification step in agent workflows.
- Designing verifiers and reward signals for coding agents.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-23
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12f0a8da0164c8)
