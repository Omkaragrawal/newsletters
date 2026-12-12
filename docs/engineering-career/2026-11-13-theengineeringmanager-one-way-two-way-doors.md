---
title: "One-way and two-way doors"
source: "The Engineering Manager (James Stanier)"
date: 2026-11-13
topic: engineering-career
tags: [decision-making, engineering-management, velocity, technical-leadership]
link: "https://theengineeringmanager.substack.com/p/one-way-and-two-way-doors"
gmail_thread: "1a1d5f756763c8b7"
---

## Summary

Expands on Bezos's Type 1 / Type 2 decision framework for engineering teams. Irreversible "one-way door" decisions deserve slow, careful treatment and escalation, while reversible "two-way door" decisions should be made fast by the people closest to the work. The article covers the common failure of treating everything as a one-way door, the subtler danger of one-way doors disguised as two-way doors, and how to roll the framework out to a team.

## Key takeaways

- One-way doors in engineering: choosing the primary database, publishing a public API, multi-year vendor contracts, deleting customer data. Two-way doors: release cadence, feature flags, UI tweaks.
- Treating everything as a one-way door creates permission culture and makes decision speed the organisation's bottleneck; commit to answering escalations within something like 24 hours.
- Watch for disguised one-way doors: data models that can't evolve without breaking changes, customer commitments, code other teams start building on. Reversibility depends on who would have to do the reversing.
- Judge reversibility by the practical cost of walking back, not technical revertability: code reverts with a commit, but a public API has users.
- Decide most two-way doors with ~70% of the information and invest in noticing and reversing bad calls quickly.
- Publish guidelines with examples and owners, keep decision logs (beyond ADRs), and when asking leadership, frame it: "This is a two-way door, here's how we reverse it; we proceed Friday unless you object."

## Links

- [2015 letter to Amazon shareholders](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm) — Jeff Bezos's letter that introduces Type 1 (irreversible, one-way door) and Type 2 (reversible, two-way door) decisions, and warns that large companies slow down by applying the heavy Type 1 process to everything.
- [2021 shareholder letter](https://www.aboutamazon.com/news/company-news/2021-letter-to-shareholders) — Andy Jassy's first letter as Amazon CEO, crediting iterative innovation, hiring builders, autonomous teams and long-term thinking for Amazon's growth through the pandemic.
- [2009 letter](https://www.berkshirehathaway.com/letters/2009ltr.pdf) — Warren Buffett's letter to Berkshire Hathaway shareholders on 2009 results, including his description of letting subsidiaries run themselves while headquarters only allocates capital, controls risk and picks managers.
- [2016 letter](https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders) — Bezos on avoiding "Day 2" decline: decide with about 70% of the information you would like, and use "disagree and commit" to move on without consensus.
- [architecture decision records](https://adr.github.io/) — Home of the ADR community, explaining what architectural decision records are, why to capture decisions, and linking to templates, tools and further reading.

## Packages and tools

- [Slack](https://slack.com/) — Team chat; the article mentions Slack threads as one place where decisions get made and should be logged. · area: utilities

## Worth learning next

- Writing lightweight ADRs and decision logs for a backend team.
- Pre-mortems and inversion for high-risk architecture decisions such as API versioning or database migrations.

## Source

- Issue on the web: https://theengineeringmanager.substack.com/p/one-way-and-two-way-doors
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d5f756763c8b7)
