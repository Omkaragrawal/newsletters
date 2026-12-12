---
title: "Inside Ramp's AI Transformation"
source: "The Pragmatic Engineer"
date: 2026-12-01
topic: llm-usage
tags: [coding-agents, ai-infrastructure, testing, llm-routing, case-study]
link: "https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation"
gmail_thread: "1a2326a629521029"
---

## Summary

A deep dive into how fintech Ramp (~300 engineers) went AI-native in about two years through seven decisions: building its own AI infrastructure (model router, managed agent harness, coding agent), investing in quality gates before agents, embracing new ways of working, not mandating tools, automating fixes, making agent sessions shared, and turning non-engineers into builders. It also lists what did not work. (The email is cut off after decision #3; the rest is on the web.)

## Key takeaways

- Ramp Router began as a waterfall fallback across LLM providers; routing every call through it gave per-team cost and latency visibility, then cost/deadline-aware routing, cutting the AI bill about 30%.
- Laminar, an in-house managed agent harness built by three engineers, covers durable execution, sandboxed code execution, subagents, multiplayer sessions, lifecycle hooks, internal MCP/API integration and full trace observability. Reasons to build: speed, avoiding provider lock-in, owning traces.
- Quality gates first: about 3,500 end-to-end tests run in ~5 minutes with ~0.1% flakiness by recording and replaying HTTP traffic (VCR-style), plus static analysis and unit tests. An adversarial agent (Testo) generates throwaway tests per PR against staging; feature flags guard every change.
- Agent pipeline: coding agent authors the PR, a review agent comments after deterministic checks, a "Stamp Buddy" decides if human review is needed and picks the reviewer; a human still clicks deploy, and post-deploy and support-ticket agents reproduce and propose fixes.
- New realities: engineers own code they have not read and must focus on validating outputs; small fixes and tech debt are now worth doing; rewrites are cheap but edge cases are easy to forget; design docs are thinner and planning starts with an agent and Slack.
- What did not work: local agents, each team building its own harness, and tying AI spend to business outcomes; code committed rose about 6x while product releases stayed flat.

## Links

- [Cohere.io](http://cohere.io) — The support-automation startup built on GPT-3 that Ramp acqui-hired, whose team seeded its applied AI work. (summary from the article)
- [Testing on the Toilet: Change-Detector Tests Considered Harmful](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html) — A Google Testing Blog post arguing that tests which only mirror the implementation break on every change without catching real defects, so they should be rewritten or deleted; Ramp cites it to explain why its agent-generated per-PR tests are thrown away.

## Packages and tools

- [Ramp Router](https://router.com/) — Ramp's model router: started as a fallback chain across LLM providers, now gives per-team cost and latency data and cost- or deadline-aware routing. · area: ai-llm
- [Laminar](https://builders.ramp.com/post/building-laminar) — Ramp's in-house managed agent harness with durable execution, sandboxes, subagents, multiplayer sessions and full traces. · area: ai-llm
- [Ramp Inspect](https://inspect.com) — Ramp's in-house background coding agent and cloud dev environment. · area: ai-llm
- [Pi](https://github.com/earendil-works/pi) — Minimal open-source coding-agent harness, cited as an example of simple harnesses that are easy to fork compared with a reliable managed platform. · area: ai-llm
- [VCR](https://github.com/vcr/vcr) — Ruby library that records HTTP interactions and replays them in tests; inspired Ramp's fast record-and-replay end-to-end suite. · area: testing
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — Protocol Laminar uses to connect agents to internal tools and APIs. · area: ai-llm

## Worth learning next

- An LLM gateway with fallback, per-team cost attribution and deadline-aware routing for a Node.js platform.
- Record/replay HTTP testing (e.g. Polly.js or nock recordings) to make end-to-end suites fast and stable enough for agent-driven development.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2326a629521029)
