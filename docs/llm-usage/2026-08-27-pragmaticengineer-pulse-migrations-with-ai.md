---
title: "The Pulse: We need to talk about migrations with AI"
source: "The Pragmatic Engineer"
date: 2026-08-27
topic: llm-usage
tags: [migrations, ai-assisted-coding, testing, codemods, react]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-we-need-to-talk-about-migrations-b3d"
gmail_thread: "1a044735ef24e929"
---

## Summary

A free excerpt from The Pulse that starts from OpenAI's case study claiming Asana removed Enzyme (moving to React Testing Library) in two weeks for about $12K of model and infra cost, against a "five years, $6M" estimate. Gergely shows why Enzyme and RTL tests differ so much (component-instance testing vs testing the rendered DOM), compares Airbnb's 2025 LLM migration of 3,500 Enzyme test files, and gets the backstory from Asana's developer productivity lead: the migration had been running since 2024 at low "opportunistic" priority, and the $6M was a back-of-envelope per-file estimate. The conclusion is that AI makes long-avoided, low-priority migrations practical, as long as engineers design the verification loops.

## Key takeaways

- The real win from AI migrations is shortening the window where old and new libraries must both be supported; that dual-support period is what made migrations painful, more than the typing.
- Headline "years and millions saved" numbers usually come from naive per-file estimates (minutes per file times files times hourly rate) that ignore learning effects; treat them as "a lot of work", not as savings.
- Airbnb's pattern: run a simple retry loop first (75% of 3,500 files migrated in four hours), then build a richer refactor pipeline for the hard tail (97% after four days), and finish the last 3% by hand in a week.
- Enzyme tests operate on component instances while React Testing Library queries the rendered DOM the user sees, so a migration is a change of testing approach, not a syntax swap.
- Other data points: Uber moved 600,000 tests (15M lines) from JUnit 4 to JUnit 5 in four months with two engineers and AI; Bun's Zig to Rust port (530,000 lines) took about two weeks and $165K of API cost.
- After a first run, it is worth optimising migration cost (cheaper or open models), since a $12K run repeated across many migrations adds up.

## Links

The email carries Substack tracking redirects; clean URLs were found by search. The fetch budget was used up, so summaries come from the issue text.

- [OpenAI: Asana and Codex](https://openai.com/index/asana) — OpenAI's case study: Codex helped Asana remove Enzyme in 1.5 weeks of engineering effort for about $12K, against a prior plan estimated at five years and roughly $6M. (not read: fetch limit)
- [Asana: We migrated off Enzyme in 2 weeks. It should have taken five years](https://asana.com/inside-asana/migrating-off-enzyme-2-weeks) — Asana's own write-up of the Enzyme to RTL migration with Codex. (not read: fetch limit)
- [Airbnb: Accelerating Large-Scale Test Migration with LLMs](https://airbnb.tech/?p=366) — Airbnb's March 2025 post on migrating 3,500 Enzyme test files in six weeks with an LLM pipeline, against a 1.5 engineering-year manual estimate. (not read: fetch limit)
- [Uber: JUnit migration](https://www.uber.com/blog/junit-migration/) — Uber's account of moving 600,000 unit tests from JUnit 4 to JUnit 5 with two engineers and AI in four months. (not read: fetch limit)
- [Bun in Rust](https://bun.com/blog/bun-in-rust) — Bun's port from Zig to Rust, cited as about 530,000 lines in two weeks for $165K of API cost. (not read: fetch limit)
- Document Object Model explainer — Background on the DOM, the data structure for the HTML the browser renders. (not read: link not resolved)
- React Testing Library author on testing trade-offs — Why testing rendered output rather than component internals changes how tests are written. (not read: link not resolved)

## Packages and tools

- [enzyme](https://www.npmjs.com/package/enzyme) — Legacy React component testing utility that tests component instances; the migration source. · area: testing
- [@testing-library/react](https://www.npmjs.com/package/@testing-library/react) — React Testing Library, tests the rendered DOM like a user would; the migration target. · area: testing
- [JUnit 5](https://junit.org/junit5/) — Java testing framework Uber migrated to from the unsupported JUnit 4. · area: testing
- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent used for Asana's migration. · area: ai-llm
- [Bun](https://www.npmjs.com/package/bun) — JavaScript runtime whose codebase was ported from Zig to Rust with AI. · area: runtime

## Worth learning next

- Designing a verification loop for an AI-driven migration (tests, type checks, snapshot diffs) on a Node.js codebase, e.g. CommonJS to ESM or Jest to Vitest.
- Codemods (jscodeshift, ts-morph) as the deterministic half of an AI migration pipeline.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-we-need-to-talk-about-migrations-b3d
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a044735ef24e929)
