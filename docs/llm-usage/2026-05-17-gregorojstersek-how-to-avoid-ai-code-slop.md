---
title: "How to Avoid AI Code Slop"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-05-17
topic: llm-usage
tags: [ai-code-review, spec-driven-development, code-quality, ai-assisted-coding, claude-code]
link: "https://newsletter.eng-leadership.com/p/how-to-avoid-ai-code-slop"
gmail_thread: "19e36d90d1e08045"
---

## Summary

Guest post by Ankit Jain (CEO of Aviator) on what should replace line-by-line code review when AI writes most of the code. He lists six ways AI code goes wrong while looking right, explains why review and tests miss them (the intent behind AI code is lost in unsaved prompts), and argues for moving the approval gate upstream to a reviewed spec. Aviator tested this on a full-stack, per-repository config feature built with zero hand-written app code: a team-reviewed spec, Claude Code implementing it in four phases, and a second agent verifying the acceptance criteria. He closes with five guardrails teams can adopt one at a time.

## Key takeaways

- Review the intent before the code: a design problem caught in spec review is a one-sentence fix, while the same problem caught in code review can mean rework across several PRs.
- Six slop patterns to watch for: plausible but wrong logic, over-engineering (200 lines where 15 would do), ignoring repo conventions, hallucinated or deprecated APIs, defensive overreach that silently swallows errors, and cargo-cult patterns such as retries or circuit breakers that don't fit the call.
- Aviator's experiment: about 10 hours of spec review produced 14 acceptance criteria with 65 checkable items; the agent wrote about 6k lines (40% app, 40% tests, 20% generated GraphQL), and a verifier agent checked all 65 items in six minutes (60 pass, 4 fail, 1 partial).
- Spec review and code review catch different things: specs catch missing requirements and scope gaps, while human code review still caught convention issues (imports, duplicated enums, naming) and one stale-state bug, about 10 comments per PR.
- Keep a team "slop register" of mistakes AI keeps making in your codebase, and feed it both into prompts (prevention) and into CI checks (detection).
- Start small: for AI tasks above a complexity threshold, require two or three sentences of scope, a list of acceptance criteria and an explicit out-of-scope note in the PR; AI can draft all three.

## Links

- [Code Review is the New Bottleneck For Engineering Teams](https://newsletter.eng-leadership.com/p/code-review-is-the-new-bottleneck) — Gregor's earlier piece on why faster AI code generation moves the bottleneck to review. (not read: fetch limit)
- [How to Kill the Code Review](https://latent.space/p/reviews-dead) — Ankit Jain's earlier essay on Latent.Space arguing traditional code review no longer works as a quality gate for AI-speed development. (not read: fetch limit)
- [What if Code Review Happened Before the Code was Written?](https://www.aviator.co/blog/?p=5600) — Aviator's write-up of the spec-first, intent-driven verification experiment described in this post. (not read: fetch limit)
- [Aviator](https://www.aviator.co/) — The guest author's company, which builds developer-workflow and verification tooling. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Used to turn a PRD into a spec by asking clarifying questions, then to implement it in phases. · area: ai-llm
- [Aviator Verify](https://aviator.co/verify) — Aviator's tool for verifying code against written intent and acceptance criteria. · area: ai-llm

## Worth learning next

- Try a lightweight spec template (scope, acceptance criteria, out of scope) for your next AI-assisted Node.js feature, and have a second agent check the PR against it.
- Start a slop register for your repo and turn the top entries into lint rules or CI checks.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-avoid-ai-code-slop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e36d90d1e08045)
