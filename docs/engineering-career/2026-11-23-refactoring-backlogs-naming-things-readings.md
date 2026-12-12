---
title: "Backlogs, naming things, and readings!"
source: "Refactoring"
date: 2026-11-23
topic: engineering-career
tags: [engineering-management, backlog, code-review, ai-coding]
link: "https://refactoring.fm/p/backlogs-naming-things-and-readings"
gmail_thread: "1a20816885224dac"
---

## Summary

A Monday Ideas edition with two short management ideas and three recommended reads. It suggests keeping a "parking lot" for raw ideas separate from the committed engineering backlog, and makes the case (via a conversation with Rands) for naming recurring team patterns so a team has shared vocabulary. The readings cover why engineering quality still matters with AI, and a benchmark comparing AI review agents with humans.

## Key takeaways

- Capture ideas from anyone with minimal structure (problem, who suggested it, one line of context) in a parking lot; refine them into stories on a regular cadence before they reach the backlog.
- Over time aim for PMs giving good context and engineers making tactical product decisions, with PMs shifting toward strategy.
- Naming patterns ("free electron", "incrementalists vs completionists") turns vague observations into vocabulary a team can act on.
- AI makes shipping the current feature easier but not setting up the next one; a messy codebase costs more tokens on every agent change, so code quality now has a direct time and money cost.
- On a benchmark of human-confirmed bugs, the best AI review agent caught 72%, humans about half, and both together 82%, because they catch different kinds of bugs.

## Links

### Last week's essay

- [For us, AI is finally delivering](https://refactoring.fm/p/for-us-ai-is-finally-delivering) — Luca describes the patterns behind his team's "bot org" of AI agents (roles like chief of staff and PM bots, custom tools, feedback loops, a shared knowledge base and retrospectives) plus updates on Tolaria and his game project; the issue also points here for his 10/10 code health gate.

### Capture ideas in a parking lot

- [How to Take Notes](https://refactoring.fm/p/how-to-take-notes) — Luca's review of Sönke Ahrens' How to Take Smart Notes and how a Zettelkasten-style habit, "writing is thinking", and separating capture from refinement fed hundreds of articles and evergreen notes.
- [How to Build a Product Engineering Culture](https://refactoring.fm/p/how-to-build-a-product-engineering) — A practical handbook based on Atono's public process docs: keep backlogs short, write user stories around problems rather than solutions, use feature flags to ship sooner, and run an efficient bug process.

### Name the patterns you see

- [The Power of Stories — with Rands](https://refactoring.fm/p/the-power-of-stories-with-michael) — Podcast episode 66 with Michael Lopp on writing as a lifelong practice, naming concepts, using stories to give feedback, coding managers returning thanks to AI, and lessons from Managing Humans.

### Weekly readings

- [Engineering Still Matters](https://franciscotrindade.me/blog/engineering-still-matters/) — Francisco Trindade argues that AI made building easier but not preparing for what comes next, so engineers still own the quality bar that keeps software cheap to build, run and change.
- [Cognitive Mercantilism](https://contraptions.venkateshrao.com/p/cognitive-mercantilism) — Venkatesh Rao compares AI anxiety to the mindset of early capitalism, where wealth was seen as fixed and hoarded, and suggests abundant machine intelligence could create new demand and a different kind of labour politics.
- [Can AI review agents take humans out of code review?](https://rdel.substack.com/p/rdel-165-can-ai-review-agents-take) — Lizzie Matusov summarises a benchmark of human-confirmed bugs: the best agent found about 72%, humans about half and both together 82%; humans caught more maintainability issues, larger PRs lowered detection, and agents did worse on proprietary code.

## Packages and tools

- [Tolaria](https://tolaria.md/) — Luca Rossi's open-source, offline-first notes app that stores notes as Markdown files with relationships, Git, local agents and direct AI providers; mentioned as the project behind his code health gate. · area: utilities

## Worth learning next

- Designing a code review process that combines an AI reviewer with human review instead of replacing either.
- Backlog hygiene and intake processes for a small backend team lead.

## Source

- Issue on the web: https://refactoring.fm/p/backlogs-naming-things-and-readings
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20816885224dac)
