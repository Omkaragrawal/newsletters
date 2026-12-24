---
title: "Asking engineers, signal areas, and weekly readings"
source: "Refactoring"
date: 2026-04-13
topic: engineering-career
tags: [developer-experience, engineering-metrics, behavioral-interviews, hiring, git]
link: "https://refactoring.fm/p/asking-engineers-signal-areas-and"
gmail_thread: "19d85c8a975df348"
---

## Summary

Luca Rossi's Monday Ideas #203 has two short ideas and three readings. First, engineering metrics are lagging cues that something is off, not explanations: to find the real friction in developer experience, combine telemetry with structured conversations with engineers, such as a listening tour. Second, from a podcast with Austen McDonald (former Meta hiring committee chair), behavioral interviewers act as forecasters who use past behaviour to predict future results, and they probe a few signal areas that candidates should prepare for. The readings cover reading a codebase through git history, turning AI-session learnings into team artifacts, and where AI coaching falls short of a human coach.

## Key takeaways

- Metrics show that something is or isn't working but rarely what the problem is; ask engineers directly and pair their qualitative answers with system data to find blockers.
- Behavioral interviews probe three broad signal areas: scope and ownership, ambiguity and perseverance, and conflict resolution, communication and leadership; add company-specific signals (for example Anthropic's safety focus) from the company's site, recruiters and talks.
- Treat every follow-up question as a probe for a specific signal: ask yourself why they are asking, not just give more detail.
- Companies range from Amazon's 16 strictly applied leadership principles, through Meta's five structured behavioral areas, to Google's more technical leaning.
- Before reading a new codebase, mine git history: churn hotspots, bus factor (one author with 60%+ of commits), bug-fix clusters, commits per month and revert/hotfix frequency point to the code to read first.
- Capture recurring AI-session lessons (missing context, prompts that worked, reliable workflows, failure causes) and feed them into shared priming docs, commands, playbooks and guardrails at session, stand-up, retro and quarterly cadences.

## Links

- [How we hire AI-native engineers now (Augment Code)](https://www.augmentcode.com/blog/how-we-hire-ai-native-engineers-now) — Sponsor's post on how the company changed its hiring for AI-first engineering (not read: fetch limit).
- [Confidence is the new bottleneck (Augment Code)](https://www.augmentcode.com/blog/confidence-is-the-new-bottleneck) — Sponsor's post arguing that with AI writing code fast, trusting the output becomes the limiting factor (not read: fetch limit).
- [Accelerate](https://itrevolution.com/product/accelerate/) — The research-backed book on software delivery performance that started the push for engineering metrics (not read: fetch limit).
- [You Have Metrics — Now What?](https://refactoring.fm/p/you-have-metrics-now-what) — Earlier Refactoring piece on what to do once a team is measuring delivery and productivity (not read: fetch limit).
- [The Listening Tour](https://refactoring.fm/p/the-listening-tour) — Luca's guide to structured conversations with engineers to find friction, adapted from the book Frictionless (not read: fetch limit).
- [How to Master Behavioral Interviews — with Austen McDonald](https://refactoring.fm/p/how-to-master-behavioral-interviews-e75) — Podcast episode behind the signal-areas idea, on how interviewers use past behaviour to forecast performance (not read: fetch limit).
- [Amazon Leadership Principles](https://www.amazon.jobs/content/en/our-workplace/leadership-principles) — The 16 principles Amazon's behavioral interviews are built around (not read: fetch limit).
- [The Git Commands I Run Before Reading Any Code (Ally Piechowski)](https://piechowski.io/post/git-commands-before-reading-code/) — Five `git log` one-liners: most-changed files in the last year, `git shortlog -sn --no-merges` for bus factor, files in fix/bug commits, commits per month for momentum, and counts of revert/hotfix/rollback commits; files high in both churn and bug lists are the riskiest.
- [Feedback Flywheel (Rahul Garg, martinfowler.com)](https://www.martinfowler.com/articles/reduce-friction-ai/feedback-flywheel.html) — Sorts AI-session learnings into context, instruction, workflow and failure signals and routes each to a shared artifact (priming doc, shared commands, team playbooks, guardrails), reviewed after sessions, at stand-ups, in retros and quarterly; only recurring, team-relevant signal is worth capturing.
- The Human Weight of It (Cate Huston) — Cate uses an AI model for structured coaching problems but keeps a human coach for messier ones, because feeling seen needs a person's confidence in you (not read: failed; the email only had a tracking link).

## Packages and tools

- [Augment Code](https://www.augmentcode.com/) — AI coding agent and platform (newsletter sponsor) · area: ai-llm

## Worth learning next

- Run the five git-history commands on an unfamiliar Node.js repo before onboarding to it.
- Prepare behavioral stories for each signal area (scope, ambiguity, conflict) for senior backend and lead interviews.
- Set up a team "priming doc" and shared commands for coding agents, updated through a feedback flywheel.

## Source

- Issue on the web: https://refactoring.fm/p/asking-engineers-signal-areas-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d85c8a975df348)
