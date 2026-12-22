---
title: "AI Agent Engineering Interview #8 - The Skill Evaluation Trap"
source: "AI Interview Prep"
date: 2026-09-27
topic: ai-engineering
tags: [agent-skills, agent-evals, ai-code-review, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-8"
gmail_thread: "1a0e1f9446ae378e"
---

## Summary

An interview question: your coding agent's code-review skill shipped six months ago and nobody knows if it helps; how do you measure it from real PRs and turn evidence into edits? The answer rejects "have an LLM judge score the reviews" because that measures how good a review sounds, not whether it changed code, and builds the loop on what humans did with each comment.

## Key takeaways

- Ground truth is the outcome of each comment: addressed, ignored or pushed back, labelled by a judge over the follow-up diff; the core metric is comment acceptance rate.
- Aggregate across hundreds of PRs before concluding, then cluster failure modes (suggestions ignoring repo conventions get ignored, nits on generated files get dismissed, missing-test flags get fixed).
- Ship targeted SKILL.md diffs (add a rule, cut noise, move rare guidance to `references/`), human-approved and versioned like code.
- Gate each version by replaying on held-out PRs against the current version and a no-skill baseline.
- Acceptance rate is Goodhart-able (two trivial nits per PR = 100% acceptance, zero bugs caught), so pair precision with a recall proxy: reverts, hotfixes and bugs later traced to code the review saw but missed.
- Audit the judge too; a noisy labeller corrupts every downstream edit. "A skill is a hypothesis, not an asset."

## Links

- [AI Agent Engineering Interview #8](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-8) — The post itself; no other links.

## Worth learning next

- Logging AI review comments and their resolution from the GitHub API to compute acceptance and miss rates.
- Precision/recall framing for any LLM classifier you put in a backend pipeline.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-8
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e1f9446ae378e)
