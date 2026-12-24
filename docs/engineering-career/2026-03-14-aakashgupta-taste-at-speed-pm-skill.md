---
title: "There's a New PM Skill. It's Called Taste at Speed"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-14
topic: engineering-career
tags: [ai-prototyping, ai-pm, claude-code, ai-native-teams, code-review]
link: "https://www.news.aakashg.com/p/taste-at-speed"
gmail_thread: "19ce9907020d4370"
---

## Summary

Aakash Gupta argues that when AI makes building nearly free, the key product skill becomes "taste at speed": judging many working prototypes quickly, killing most and shipping the survivors. The case study is Boris Cherny, who leads Claude Code at Anthropic: his first hand-written PR was rejected for not using the internal agent, he now writes all his code with Claude, runs five parallel instances and ships 10-30 PRs a day. The Claude Code team writes no PRDs, prototypes dozens to hundreds of versions (about 80% never ship) and still reviews every change, first with Claude and then a human. The free part ends with caveats on why this works at Anthropic; the framework, skill-building plan and templates are behind the paywall.

## Key takeaways

- The workflow reorders: idea, several prototypes, evaluate, kill most, then write the spec for the survivor, so the spec moves from step 2 to step 6.
- Speed without taste is just a faster feature factory; the kill rate (around 80% of prototypes) is the point, not a waste.
- Judgment compounds with reps: someone evaluating 15 prototypes a week builds taste far faster than someone reviewing one spec a month.
- AI-written code still gets layered review: Claude reviews every PR first (catching about 80% of bugs), then a human approves, with type checks, linters and builds.
- Turn repeated review comments into lint rules; when the same comment shows up 3-4 times, automate it (now by asking Claude to write the rule).
- Find latent demand: watch what people already try to do with your tool (data scientists running SQL through Claude Code) and make it easier, instead of trying to create new behaviour.
- The approach depends on a small, senior team with shared context; the author expects most fast teams to work this way within about 18 months.

## Links

- [Why Product Sense is the only product skill that will matter in the AI age](https://shreyasdoshi.substack.com/p/why-product-sense-is-the-only-product) — Shreyas Doshi's argument that judgment is the lasting moat once AI tools are commoditised, split into empathy, simulation, strategic thinking, taste and creative execution. (not read: fetch limit)
- [In conversation with Boris Cherny, creator of Claude Code](https://computerhistory.org/blog/in-conversation-with-boris-cherny-creator-of-claude-code/) — An interview with Cherny on how Claude Code is built; the issue's own interview link (source of the printing-press and scribes analogy) could not be resolved, so this stands in. (not read: fetch limit)
- Claude Code, Cowork, prototyping, PRD, Figma and spec guides — Links to the author's earlier posts on each topic. (not read: link not resolved)
- Author's viral LinkedIn post on Boris Cherny — The post (215K+ impressions) that prompted this piece. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's coding agent, used in plan mode across parallel checkouts. · area: ai-llm
- [Cowork](https://claude.com/) — Anthropic's agent product for non-engineers, built in about 10 days. · area: ai-llm
- [v0](https://v0.dev/) — Vercel's AI app builder, named among tools pushing prototype-first work. · area: frontend-ui
- [Cursor](https://cursor.com/) — AI code editor. · area: ai-llm
- [Replit](https://replit.com/) — Browser IDE with an AI agent. · area: ai-llm
- [Lovable](https://lovable.dev/) — AI app builder for prototypes. · area: frontend-ui

## Worth learning next

- Run several Claude Code sessions on separate git worktrees for one feature and compare the approaches before picking one.
- Keep a tally of your recurring review comments for a month and turn the top ones into ESLint rules.

## Source

- Issue on the web: https://www.news.aakashg.com/p/taste-at-speed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce9907020d4370)
