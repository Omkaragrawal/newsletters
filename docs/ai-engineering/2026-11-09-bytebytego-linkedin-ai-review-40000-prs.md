---
title: "How LinkedIn Uses AI to Review 40,000 Pull Requests a Week"
source: "ByteByteGo"
date: 2026-11-09
topic: ai-engineering
tags: [code-review, multi-agent, evals, coding-agents]
link: "https://blog.bytebytego.com/p/how-linkedin-uses-ai-to-review-40000"
gmail_thread: "1a1c12910d3e7f97"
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

## Links

- [High-Signal AI Code Review That Adapts to Your Codebase at Scale](https://www.linkedin.com/blog/engineering/ai/high-signal-ai-code-review-that-adapts-to-your-codebase-at-scale) — LinkedIn Engineering's own post and the article's main source. Per the article, it covers the in-house reviewer that handles over 40,000 PRs a week across 10,000+ repositories, the multi-agent review, merge and verify steps, and the 63.9% comment acceptance rate measured in production. (not read: failed)
- [60 million Copilot code reviews and counting](https://github.blog/ai-and-ml/github-copilot/60-million-copilot-code-reviews-and-counting/) — GitHub's update on Copilot code review: 60 million reviews, tenfold growth since launch to more than one in five reviews on GitHub, and 12,000+ organisations running it on every PR. It describes an agentic reviewer that pulls repository context, keeps memory across reviews and reads linked issues, averaging about 5.1 comments per review with actionable feedback in 71% of them.
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — Anthropic's write-up of its Research feature, the article's example of the orchestrator-subagent pattern. A lead agent plans and spawns parallel subagents; an Opus 4 lead with Sonnet 4 subagents beat a single Opus 4 agent by 90.2% on an internal eval and cut research time by up to 90%, at roughly 15 times the tokens of a chat.
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) — The paper behind the article's point that LLM judges suit comparisons. It finds strong judges such as GPT-4 agree with human preferences over 80% of the time, about as often as humans agree with each other, while showing position, verbosity and self-preference biases.

## Packages and tools

- [GitHub](https://github.com/) — Code host that notifies reviewers, runs CI and receives the AI reviewer's line comments on each PR. · area: devops-infra
- [GitHub Copilot code review](https://docs.github.com/en/copilot/concepts/agents/code-review) — GitHub's hosted AI reviewer, cited as evidence that more teams now automate first-pass review. · area: ai-llm

## Worth learning next
- Prototype a two-model review step in CI for a Node.js repo: one model reviews the diff, a second verifies each finding against the code.
- Track acceptance rate (code changed after a comment) rather than reactions when evaluating any AI tooling your team adopts.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-linkedin-uses-ai-to-review-40000
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c12910d3e7f97)
