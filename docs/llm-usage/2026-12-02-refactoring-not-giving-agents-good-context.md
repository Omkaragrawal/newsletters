---
title: "We are (still) not giving agents good context"
source: "Refactoring"
date: 2026-12-02
topic: llm-usage
tags: [coding-agents, context-engineering, developer-productivity, ai-adoption]
link: "https://refactoring.fm/p/we-are-still-not-giving-agents-good"
---

## Summary

Walks through new DX research on AI impact in engineering teams and argues that the main thing holding coding agents back is poor context rather than model capability. It introduces DX's "Agent Experience" (AX) idea for measuring the quality of context agents get, and shows that bad context burns tokens even when the agent eventually gets the right answer. The email version is truncated before the CAFE(S) framework details.

## Key takeaways

- DX Q3 numbers: AI spend per developer up 20x in a year and PR throughput up 75%, but in high-adoption orgs PRs wait over 2x longer for review, ease of delivery rose only 3%, and time on new features moved just 57% to 59%.
- In a controlled experiment, runs with injected context failures still reached the right answer after corrections but used about 2x tokens (around 900K vs 470K): bad context is a token tax.
- More capable models do longer runs (search, re-read, guess, retry), which can make the context tax larger, so token spend is a poor adoption metric.
- Developers reporting outdated, incomplete or conflicting information were consistently less likely to rate AI as very useful (correlation, self-reported).
- Agents most often fail at the brief: unclear success criteria and assumed knowledge in tickets. Fix the docs and tickets, not just the prompt, and turn each session's corrections into better standing context.

## Worth learning next

- Writing agent-ready tickets with explicit definitions of done and acceptance checks.
- Maintaining repo-level agent context files (conventions, commands, architecture notes) for your Node.js services.
