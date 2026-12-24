---
title: "Programming an AI in 6502 assembly, deleting code gracefully, Open Source or bust, and more!"
source: "DEV Community"
date: 2026-05-12
topic: engineering-career
tags: [dev-community, coding-agents, code-review, software-design, open-source]
link: ""
gmail_thread: "19e19c43d5d40925"
---

## Summary

DEV's weekly newsletter. Its top seven picks cover an AI-driven issue-triage experiment written in 6502 assembly, watching five coding agents at once in VR, building the same project with and without AI, why models hallucinate, designing code to be easy to delete, the case for "intent review" alongside code review, and an argument for open source as the baseline for trust. It also announces the Gemma 4 writing and building challenge and upcoming Google I/O and GitHub Copilot challenges, and highlights community wins. The sponsor (an IBM AI builders challenge) is left out.

## Key takeaways

- AI agents can confidently undo decisions a team already made; recording intent (why, not just what) next to the code lets reviewers and agents check changes against it.
- Designing for deletion (small, decoupled pieces you can remove cheaply) ages better than designing for permanence.
- Comparing an AI-built and a hand-built version of the same project shows that speed numbers hide costs such as understanding and maintenance.

## Links

- [I Programmed an AI in 6502 Assembly - It Worked](https://dev.to/newellpaul/i-programmed-an-ai-in-6502-assembly-it-worked-gpi) — A tongue-in-cheek experiment that turns retro assembly into an AI-assisted issue triage workflow. (not read: fetch limit)
- [VR Coding for the AI Coding Era - Watching 5 AI Agents at Once](https://dev.to/samchon/vr-coding-for-the-ai-coding-era-watching-5-ai-agents-at-once-53gj) — Using a VR workspace to monitor several coding agents in parallel. (not read: fetch limit)
- [AI vs Non-AI: Building the Same Project Twice](https://dev.to/nandofm/ai-vs-non-ai-building-the-same-project-twice-4073) — Lessons from building one project both ways, and what raw numbers miss. (not read: fetch limit)
- [Why Does AI Lie? Hallucinations Explained Simply](https://dev.to/aws/why-does-ai-lie-hallucinations-explained-simply-1c7g) — Why models produce confident wrong answers and how to spot it. (not read: fetch limit)
- [Write Code That's Easy to Delete: The Art of Impermanent Software](https://dev.to/adamthedeveloper/write-code-thats-easy-to-delete-the-art-of-impermanent-software-19l1) — Designing for reversibility rather than permanence. (not read: fetch limit)
- [We Have Code Review. We Need Intent Review.](https://dev.to/huoru/we-have-code-review-we-need-intent-review-1i38) — After agents reverted settled decisions, a case for capturing intent alongside code. (not read: fetch limit)
- [Not Open Source Not Interested](https://dev.to/geraldew/not-open-source-not-interested-52hf) — A developer's long-held stance that open source is the minimum for trusting software. (not read: fetch limit)
- [Join the Gemma 4 Challenge](https://dev.to/devteam/join-the-gemma-4-challenge-3000-prize-pool-for-ten-winners-23in) — Builder and writer tracks around Google's Gemma 4 open models, open until May 24. (not read: fetch limit)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-4nik) — The full write-up of the picks above. (not read: fetch limit)
- [What was your win this week??](https://dev.to/devteam/what-was-your-win-this-week-96l) — Community wins thread, including a Kilo Code launch topping Product Hunt. (not read: fetch limit)

## Packages and tools

- [Gemma](https://ai.google.dev/gemma) — Google's open model family; Gemma 4 is the subject of the challenge. · area: ai-llm
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — Open-source AI coding agent mentioned in community wins. · area: ai-llm
- [Docusaurus](https://github.com/facebook/docusaurus) — Static documentation site generator. · area: frontend-ui

## Worth learning next

- Lightweight decision records (ADRs) that coding agents read before changing code.
- Modular design that keeps Node.js features easy to remove.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e19c43d5d40925)
