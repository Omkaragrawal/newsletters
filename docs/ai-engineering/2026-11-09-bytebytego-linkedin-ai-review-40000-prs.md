---
title: "How LinkedIn Uses AI to Review 40,000 Pull Requests a Week"
source: "ByteByteGo"
date: 2026-11-09
topic: ai-engineering
tags: [code-review, multi-agent, evals, coding-agents]
link: "https://blog.bytebytego.com/p/how-linkedin-uses-ai-to-review-40000"
---

## Summary
As coding agents write more code, review has become the bottleneck, so LinkedIn built an in-house AI reviewer that covers over 40,000 PRs a week, usually before a human opens them. The article compares three approaches: a vendor's hosted reviewer (generic, noisy, no control), a single model with your own rules (hallucinated and misplaced comments), and a custom multi-agent system, which LinkedIn chose. It explains the orchestrator-subagent design, layered rules, how findings are merged and verified, and how the reviewer is evaluated before release and in production, where engineers accepted about 64% of its comments.

## Key takeaways
- A useful AI reviewer must be grounded, high-signal, codebase-aware and timely; noisy generic comments quickly lose engineers' trust.
- Several subagents (often different models) review the same diff independently, so agreement between them counts as evidence.
- Duplicate findings are merged in two phases: cheap overlap of line ranges, then an LLM check for semantic sameness; merged findings rank higher.
- Findings raised by only one agent go to another model for verification; contradicted, cosmetic or already-fixed findings are dropped.
- Rules are layered: company-wide, per-repository and per-change-type, each with its own owner and subagent.
- Pre-release evals use an LLM judge with a fixed weighted rubric plus a human-labelled golden dataset for precision and recall.
- In production, acceptance means the code actually changed after a comment; a daily trend report decides which rules and prompts to keep.

## Worth learning next
- Prototype a two-model review step in CI for a Node.js repo: one model reviews the diff, a second verifies each finding against the code.
- Track acceptance rate (code changed after a comment) rather than reactions when evaluating any AI tooling your team adopts.
