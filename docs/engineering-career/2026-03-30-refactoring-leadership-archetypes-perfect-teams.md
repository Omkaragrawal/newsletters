---
title: "Leadership archetypes, perfect teams, and weekly readings"
source: "Refactoring"
date: 2026-03-30
topic: engineering-career
tags: [engineering-leadership, cto, team-building, adr, simplicity, career-growth]
link: "https://refactoring.fm/p/leadership-archetypes-perfect-teams"
gmail_thread: "19d3d900eb11df5a"
---

## Summary

Monday Ideas edition #201 from Luca Rossi. It argues that leadership archetypes (for CTOs and engineering managers) are useful as point-in-time references rather than personality labels, recaps Rob Zuber's (CircleCI CTO) view that the ideal small product team optimises for speed of learning, and closes with four recommended reads: Martin Fowler on ADRs, Citrini Research's "2028 Global Intelligence Crisis" scenario, a piece on how simplicity goes unrewarded, and Rands on his Claude Code side projects.

## Key takeaways

- Naming the archetype you operate in (e.g. Founder vs Scale-Up vs M&A CTO) makes expectations explicit; two people with the same title can have very different jobs, and the role shifts as the company grows.
- In interviews, archetypes help you read the company's situation and say "valid role, but not the one I'm best suited for" when there's a mismatch.
- Rob Zuber's ideal team keeps asking "what's the fastest way to get the information for the next decision?", which needs clear business understanding, a rapid-experimentation habit and enough trust for anyone to say "I have no idea how to do this".
- ADRs (short, numbered, immutable decision records kept in the repo) have become more valuable with AI agents, because they give agents and new teammates the "why" behind the code.
- Avoided complexity is invisible, so engineers who over-build get a better promotion story; leaders have to deliberately recognise simple solutions and removed code.

## Links

- [CTO Archetypes (Pat Kua)](https://refactoring.fm/p/cto-archetypes) — Describes eight CTO archetypes in three contexts: early stage (Founder, Startup, Fractional), growth and change (Scale-Up, M&A, Turnaround) and complexity (Group, CTPO), used to spot mismatches between what a company needs and the CTO's role. Only the intro and Founder CTO section are free. (not read: paywall)
- [The Engineering Manager Archetypes](https://refactoring.fm/p/the-engineering-manager-archetypes) — A framework of EM archetypes, inspired by Jung's recurring roles, laid out on quadrants of stability, change, people and execution to show each manager's natural strengths and failure modes. Archetype details are behind the paywall. (not read: paywall)
- [How to build product development (interview with Rob Zuber)](https://refactoring.fm/p/how-to-build-product-development) — Podcast with CircleCI's CTO on software delivery, AI's impact, building strong product teams and the trade-off between standardisation and flexibility; the written summary is for paid subscribers. (not read: paywall)
- [Interview on Spotify](https://open.spotify.com/episode/6FdD74W8LTRfFZJVCWxG0g) — Audio version of the Rob Zuber episode. (not read: failed)
- [Architecture Decision Record (Martin Fowler)](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html) — An ADR is a short document for one decision, its context and consequences; accepted ADRs are never edited, only superseded by a new one. Keep them numbered in the repo (e.g. `doc/adr`) in Markdown with a status, alternatives considered and a confidence level.
- [The 2028 Global Intelligence Crisis (Citrini Research)](https://www.citriniresearch.com/p/2028gic) — A fictional June 2028 macro memo, framed as a scenario not a forecast, where AI displaces white-collar jobs, spending falls, firms reinvest savings in more AI, and the downturn spreads from software and payments into private credit and mortgages while policy lags.
- [Nobody Gets Promoted for Simplicity](https://terriblesoftware.org/2026/03/03/nobody-gets-promoted-for-simplicity/) — Interviews, design reviews and promotions reward visible complexity; engineers should write down the judgment behind simple choices and push back on premature future-proofing, and leaders should make simplicity the default and credit people who delete code.
- [Better, Faster, and Even More (Rands)](https://randsinrepose.com/archives/better-faster-and-even-more/) — Six months of building small personal tools with Claude Code; each project has a CLAUDE.md for instructions and a WORKLOG.md session diary, plus memories, reusable skills, a custom status line and terminal tweaks.

## Packages and tools

- [adr-tools](https://github.com/npryce/adr-tools) — Command-line tool for creating and superseding numbered ADR files in a repo · area: cli-terminal
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's coding agent, used by Rands for his side projects with CLAUDE.md and WORKLOG.md · area: ai-llm
- [Ghostty](https://ghostty.org/) — Terminal emulator in Rands' setup · area: cli-terminal

## Worth learning next

- Start an `docs/adr` folder in a backend repo and write ADRs for the last two big decisions (e.g. queue choice, DB schema); point your coding agent at it.
- Map which CTO/EM archetype each target company needs when preparing for lead-level interviews.

## Source

- Issue on the web: https://refactoring.fm/p/leadership-archetypes-perfect-teams
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d3d900eb11df5a)
