---
title: "We are (still) not giving agents good context"
source: "Refactoring"
date: 2026-12-02
topic: llm-usage
tags: [coding-agents, context-engineering, developer-productivity, ai-adoption]
link: "https://refactoring.fm/p/we-are-still-not-giving-agents-good"
gmail_thread: "1a2366b60ede295f"
---

## Summary

Walks through new DX research on AI impact in engineering teams and argues that the main thing holding coding agents back is poor context rather than model capability. It introduces DX's "Agent Experience" (AX) idea for measuring the quality of context agents get, and shows that bad context burns tokens even when the agent eventually gets the right answer. The email version is truncated before the CAFE(S) framework details.

## Key takeaways

- DX Q3 numbers: AI spend per developer up 20x in a year and PR throughput up 75%, but in high-adoption orgs PRs wait over 2x longer for review, ease of delivery rose only 3%, and time on new features moved just 57% to 59%.
- In a controlled experiment, runs with injected context failures still reached the right answer after corrections but used about 2x tokens (around 900K vs 470K): bad context is a token tax.
- More capable models do longer runs (search, re-read, guess, retry), which can make the context tax larger, so token spend is a poor adoption metric.
- Developers reporting outdated, incomplete or conflicting information were consistently less likely to rate AI as very useful (correlation, self-reported).
- Agents most often fail at the brief: unclear success criteria and assumed knowledge in tickets. Fix the docs and tickets, not just the prompt, and turn each session's corrections into better standing context.
- DX's AX measures context quality with the CAFE(S) framework (Clarity, Actionability, Fidelity, Efficiency); a single failed dimension can sharply raise token use, and AX feedback is meant to drive fixes to docs and agent instructions.

## Links

- [The State of AI Impact in Engineering](https://refactoring.fm/p/the-state-of-ai-impact-in-engineering) — The earlier walkthrough of DX's Q2 report: over half of code AI-generated and median weekly throughput up 37%, but developer experience and trust in code fell, PRs grew, and bigger AI budgets did not bring matching innovation.
- [DevEx is for humans, AX is for agents](https://getdx.com/whitepaper/devex-is-for-humans-ax-is-for-agents/) — DX's whitepaper introducing Agent Experience, a way to score the context coding agents receive using the CAFE(S) dimensions, with findings that context failures inflate token use and that AX can spot them so teams can improve docs and instructions.
- [Tolaria](https://tolaria.md/) — Luca's open-source Markdown notes app with Git, local agents and direct AI providers; he uses it as the example where unclear tickets send agents off track.
- [Unblocked](https://getunblocked.com/) — A context layer for coding agents that pulls reconciled context from code, chats, issues, docs and production systems; Luca says integrating it made his agents better and faster.

## Packages and tools

- [DX](https://getdx.com/) — Developer intelligence platform that runs quarterly AI impact research and now measures Agent Experience (AX) for coding agents. · area: observability
- [Unblocked](https://getunblocked.com/) — Context service that fetches and digests code, conversation, issue and doc context on behalf of coding agents. · area: ai-llm
- [Tolaria](https://tolaria.md/) — Open-source, offline-first notes app storing notes as Markdown with Git and local AI agents. · area: utilities

## Worth learning next

- Writing agent-ready tickets with explicit definitions of done and acceptance checks.
- Maintaining repo-level agent context files (conventions, commands, architecture notes) for your Node.js services.

## Source

- Issue on the web: https://refactoring.fm/p/we-are-still-not-giving-agents-good
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2366b60ede295f)
