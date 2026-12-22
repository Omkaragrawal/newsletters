---
title: "The Most Important Laws you Need to Know For Leading Engineering Teams"
source: "Engineering Leadership"
date: 2026-09-21
topic: engineering-career
tags: [engineering-management, conways-law, estimation, metrics, team-structure]
link: "https://newsletter.eng-leadership.com/p/the-most-important-laws-you-need"
gmail_thread: "1a0c377a56a02ad2"
---

## Summary

Guest author Dr Milan Milanović (author of Laws of Software Engineering) walks through six laws he keeps seeing in teams, each with a story from his career: Conway's, Brooks's, Goodhart's, Hofstadter's, Amdahl's and Amara's, plus side notes on the bus factor and the Lindy effect. He argues AI makes them more relevant, because faster building moves the bottleneck to coordination and leadership, and ends with a diagnostic checklist for a slow team. The sponsor webinar slot is left out.

## Key takeaways

- Conway's Law: a banking monolith could only be split into a modular monolith after the team was reorganised into sub-teams, each owning one module; do not copy another company's structure (such as the Spotify model) because it solved their coordination problem.
- Brooks's Law in numbers: 8 people have 28 communication paths, 6 have 15; a late team got faster after two people left. Little's Law (L = λW) shows why: 20 items in progress at 5 per week means 4 weeks lead time, and doubling WIP doubles it, so cut WIP before adding people.
- Goodhart's Law: lines of code, coverage, tickets closed and now token spend ("tokenmaxxing" leaderboards) become gamed targets; use metrics as proxies next to what shipped and whether users got value.
- Raise the bus factor deliberately: pair the only person who knows a system (billing, in his example) with someone before they leave or go on holiday.
- Hofstadter and the ninety-ninety rule: the last 10% (integrations, auth, edge cases) takes as long as the first 90%; his rule of thumb is "a few minutes" becomes an hour and "a few hours" a day, with no estimates for roadmaps beyond a quarter.
- Amdahl's Law explains uneven AI gains: if half the workflow is sequential (decisions, reviews, approvals) the maximum speed-up is 2x, so shrink the human-in-the-loop and approval queues, not just coding time.
- Treat innovation as a budget: keep most of the stack on proven, long-lived tech (Lindy effect) and run small bets on hyped tools, expanding only what works.

## Links

The email had only redirect links, so items are listed without URLs.

- Laws of Software Engineering (book by Milan Milanović) — the book this article adapts (not read: from issue text).
- Spotify model, Little's Law, queuing theory, ninety-ninety rule, Parkinson's Law, hype cycle, Dunning-Kruger effect, Ringelmann effect, broken windows theory and Linus's Law — reference pages the article points to for each concept (not read: from issue text).
- AI token leaderboards — reporting on companies ranking engineers by AI token spend (not read: from issue text).

## Worth learning next

- Measure WIP, throughput and lead time on your own team board and apply Little's Law before asking for headcount.
- Map service ownership against team structure (Conway) for a Node.js microservices estate.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/the-most-important-laws-you-need
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c377a56a02ad2)
