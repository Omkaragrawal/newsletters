---
title: "How to Use Critical Chain Methodology in Engineering Teams"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-05-24
topic: engineering-career
tags: [project-management, estimation, engineering-management, delivery]
link: "https://newsletter.eng-leadership.com/p/how-to-use-critical-chain-methodology"
gmail_thread: "19e5ae21c0574203"
---

## Summary

Guest author Karol Wójciszko, a senior engineering manager at Webinterpret, shows how he adapted Eliyahu Goldratt's critical chain project management (from the book *Critical Chain*, built for manufacturing and construction) to a software team. Each task's estimate is cut in half, and the removed time becomes a shared project buffer; the manager then tracks buffer consumed against scope delivered, not individual tasks. A four-week case study (17 tasks, 70 story points, three engineers) went from a red alert in week 1 to finishing with 83% of the buffer used. The post ends with the Jira automation and Google Sheets setup that makes the method run on about ten minutes a week.

## Key takeaways

- Cut every estimate by 50% (or start at 20-30%) and pool the removed time as a project buffer; this captures early finishes that Parkinson's Law would otherwise silently absorb, while overruns draw from the shared pool.
- Two non-negotiable rules: never penalise anyone, even informally, for exceeding the aggressive estimate, and track only the team-level buffer versus progress, never per-task lateness.
- With story points, use the team's historical median cycle time per point value (median, not mean, to ignore outliers like a vacation mid-task), computed by the manager outside the team.
- Signal: compare % buffer consumed with % scope delivered. In the case study week 1 showed 26% vs 16% (red) although velocity looked normal; a 30-minute retro found unclear requirements, and fixing them led to 63% vs 70% in week 3 and 83% vs 100% at the end.
- Zones drive action: green means leave the team alone, yellow means watch the trend, red (buffer more than 5 points ahead of progress) means run a short retro to find the constraint.
- It fails with junior-heavy teams (they take the target personally), burned-out teams, very senior teams whose estimates are already tight, and any project with shifting scope; use it on locked-scope epics about once a quarter.
- Automation: a Jira rule sets the due date from story points when a ticket moves to In Progress (using `plusBusinessDays`), and a JQL import into Google Sheets of Done tickets in the epic computes cycle time, buffer use and the gauge zone.

## Links

- [Karol Wójciszko on Substack](https://substack.com/@karolwojciszko) — Profile of the guest author, who writes the Engineering Leader's Playbook newsletter on engineering management. (not read: fetch limit)

## Packages and tools

- [Jira Automation](https://www.atlassian.com/software/jira) — Rule engine in Jira used here to set aggressive due dates from story points when a ticket starts. · area: devops-infra

## Worth learning next

- Pull last quarter's cycle times per story-point size from your tracker's API and look at the median versus mean spread; it tells you how much padding your estimates carry.
- Read about Goldratt's Theory of Constraints, the idea behind finding the one constraint (here, unclear scope) that limits the whole project.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-use-critical-chain-methodology
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5ae21c0574203)
