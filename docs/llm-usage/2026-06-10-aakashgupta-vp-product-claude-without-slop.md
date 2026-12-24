---
title: "How a VP of Product Uses Claude Without Producing Slop | Matthew Wensing, Customer.io"
source: "Product Growth (Aakash Gupta)"
date: 2026-06-10
topic: llm-usage
tags: [claude, prompting, ai-workflows, product-management, podcast]
link: "https://www.news.aakashg.com/p/claude-vp"
gmail_thread: "19eae75e4a508970"
---

## Summary

A podcast write-up with Customer.io's VP of Product and Design on using Claude for leadership-level work without producing generic output. His framing: Claude behaves like a brilliant new hire that races to a deliverable before it understands the problem, and executives filter out one-shot output instantly because it flattens months of context. The fix is long, layered sessions where context is fed piece by piece, eager suggestions are cut off and the final output is earned. The post walks through building an all-hands roadmap deck in six hours, developing a pricing philosophy by starting from an abstract model, and his team's Slack bots for data analysis, thread scanning and document consistency.

## Key takeaways

- Feed context in layers and hold back the deliverable: a 200-turn session ending in one strong document beats accepting the first draft; stop the model's premature "next step" suggestions.
- Pivot, don't write: ask the model to reorganise one artifact (a demo-day transcript) into the shape of another (the strategy doc's three themes), giving shaped raw material rather than finished prose.
- Build slides first, then feed screenshots back and ask for a talk track that adds what the slide doesn't say, using all the context already loaded.
- To avoid pattern-matched generic output, start with an abstract model (a 2x2 lifecycle grid) without naming the domain, add complexity one rule at a time, and reveal the real domain (pricing) only at the end as a stress test.
- Over-prompting is like a game host explaining every exception before anyone plays: give core rules first, let the model stabilise, then add exceptions.
- Useful internal agents: a Slack bot over Snowflake for natural-language analysis (answers verified before going into exec reports), a channel scanner that surfaces threads needing product input at set times, and a bot that checks new documents against the company's official docs for contradictions and flags stale ones.

## Links

- The email's links (episode, Customer.io, related posts such as "PM's Guide to Claude", "How to Become a Builder PM", "How to Build Product Strategy with Claude Code", "My Claude Code PM OS" and "Team OS") are all tracking redirects and could not be resolved to clean addresses. (not read: failed)

## Packages and tools

- [Claude](https://claude.ai) — Used on desktop and by voice for long, iterative thinking sessions. · area: ai-llm
- [Snowflake](https://www.snowflake.com/) — Data warehouse behind the team's natural-language analysis bot in Slack. · area: databases-orms

## Worth learning next

- Try the "abstract first, domain last" approach on a system design problem to see whether it yields less template-like designs.
- Build a small document-consistency checker: embed your team's ADRs and flag new design docs that contradict them.

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-vp
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eae75e4a508970)
