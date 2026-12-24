---
title: "Why AI coding agents failed (at first)"
source: "The New Stack"
date: 2026-02-20
topic: llm-usage
tags: [coding-agents, context-engineering, knowledge-management, vibe-coding, developer-tools]
link: ""
gmail_thread: "19c7b5b340c22f56"
---

## Summary

Issue 508 of The New Stack's weekly mail. The feature argues that coding agents were weak out of the box because they knew nothing about a company's internal systems, frameworks and conventions, and that agentic knowledge bases (curated, machine-readable context about how systems are really used) are what closed the gap. The reader-favourites section covers Karpathy retiring "vibe coding" in favour of a more disciplined name, VS Code 1.109 turning the editor into a multi-agent hub, the former GitHub CEO's new startup Entire, a warning that a large share of agentic AI projects will be cancelled, and the Bluefin Linux desktop.

## Key takeaways

- Agents fail on real codebases mainly from missing context, not missing intelligence: give them a maintained knowledge base of internal APIs, frameworks and practices and they need less clarification over time.
- A knowledge base for agents is a living asset: it should capture how systems are used in practice (conventions, gotchas), not only reference docs.
- Karpathy now frames serious AI-assisted work as "agentic engineering": the human designs, supervises and reviews agents rather than accepting output on vibes.
- The editor is becoming the control surface for several agents at once (local and cloud), so review and orchestration skills matter as much as prompting.
- Many agentic AI projects get cancelled because organisations chase several goals (tech, data, operating model) at once without one strategy; tie each project to a measured business outcome.

## Links

- [Why AI coding agents failed (at first): agentic knowledge bases](https://thenewstack.io/?p=22815298) — Feature by Bill Doerrfield: a LinkedIn staff engineer explains that early coding agents lacked awareness of internal systems, and that agentic knowledge bases now give them that context so they handle harder tasks with fewer repeated questions. (not read: fetch limit)
- [You can't fire a bot: The blunt truth about AI slop and your job](https://pocketcasts.com/podcast/the-new-stack-podcast/18910720-189c-0132-b004-5f4c86fd3263/you-cant-fire-a-bot-the-blunt-truth-about-ai-slop-and-your-job/be47d7f2-c604-4f8a-9b76-0c3a8de944b3) — TNS Makers episode with Writer's Matan Paul Shetrit: people are now editors of AI output and own its quality, and specialised models are where enterprises are heading. (not read: fetch limit)
- [Vibe coding is passé. Karpathy has a new name for the future of software](https://thenewstack.io/vibe-coding-is-passe-karpathy-has-a-new-name-for-the-future-of-software/) — Karpathy says models have improved enough that loose "vibe coding" is outdated and proposes agentic engineering as the term for supervised, structured agent work. (not read: fetch limit)
- [VS Code becomes a multi-agent command center for developers](https://thenewstack.io/vs-code-becomes-multi-agent-command-center-for-developers/) — The January 2026 release (v1.109) positions VS Code as the home for running and managing several coding agents. (not read: fetch limit)
- [GitHub's former CEO launches a developer platform for the age of agentic coding](https://thenewstack.io/?p=22814822) — Thomas Dohmke, who left GitHub in August 2025, launches Entire, a platform built around agent-written code. (not read: fetch limit)
- [Why 40% of AI projects will be canceled by 2027](https://thenewstack.io/?p=22815102) — Argues most organisations risk losing the agentic AI race because they fight three battles at once without a unified strategy. (not read: fetch limit)
- [Bluefin Linux: ChromeOS simplicity meets Linux power](https://thenewstack.io/bluefin-linux-chromeos-simplicity-meets-linux-power/) — Profile of Bluefin, an image-based Fedora desktop that aims to be as low-maintenance as ChromeOS while keeping full Linux power for developers. (not read: fetch limit)

## Packages and tools

- [Visual Studio Code](https://github.com/microsoft/vscode) — Code editor; v1.109 adds multi-agent development features. · area: build-tooling
- [Entire](https://www.geekwire.com/2026/former-github-ceo-launches-new-developer-platform-with-huge-60m-seed-round/) — New developer platform from GitHub's former CEO, built for agentic coding. · area: ai-llm
- [Bluefin](https://github.com/ublue-os/bluefin) — Image-based Fedora Atomic desktop aimed at developers and container workflows. · area: devops-infra

## Worth learning next

- Writing an AGENTS.md or internal knowledge base for a Node.js service so coding agents follow its conventions.
- Running several agents in parallel safely: branch isolation, review gates and CI checks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7b5b340c22f56)
