---
title: "How Meta Is Reinventing Product Management"
source: "Lenny's Newsletter"
date: 2026-06-24
topic: engineering-career
tags: [ai-pm, ai-native-teams, ai-adoption, product-management, podcast]
link: "https://www.lennysnewsletter.com/cp/203444316"
gmail_thread: "19efae6fcc0117ab"
---

## Summary

A cross-post of an episode of The Skip, in which the host talks with Jagjit Chawla, a VP of Product at Meta who runs a large part of the Facebook app (Feed, Reels, Search), about how product management at Meta has changed with AI. A personal agent replaces the status chain with a nightly read of diffs, messages and docs; product review docs, decision logs and data questions are drafted by agents; and the PRD has shrunk to a paragraph, a prototype and an eval set. The episode also covers the downsides: judgment becomes the bottleneck, and AI-written code raised incident counts until Meta added validation agents in front of production.

## Key takeaways

- A one-person agent setup built from off-the-shelf tools gives Chawla a 7 a.m. red/yellow/green punch list from overnight code diffs, chats and docs; a nightly loop compares his real comments with the agent's predictions, and it took about six months to become accurate.
- The PRD is now one paragraph plus a working prototype, with an eval set added for ML-heavy features; PMs sit in pods of about five and judge outputs alongside engineers.
- An analytics agent reusing the data-science team's existing queries answers questions in about five minutes that used to need a 24-hour hand-off.
- AI-generated code increased incidents; Meta answered with safeguard agents that check changes before production, because at two billion daily users a 0.1% crash rate hits tens of millions of people.
- Agent output is only as good as the underlying records: Meta's habit of documenting every experiment and result is what makes this work.
- When anyone can produce a 50-page deck in 30 minutes, the reviewer's judgment is the bottleneck; filter inbound ideas with agents, and rank ideas first, agency second, AI tools third.
- To create room for change, the org cancelled all meetings for a week to learn and build, then named one internal "AI captain" per function (PM, design, data science, engineering).

## Links

- The post names no linked articles; it mentions Nikhyl.AI and Skip Coach (the host's products) without addresses.

## Worth learning next

- Designing pre-production validation (policy checks, canaries, automated review agents) for AI-written changes in a Node.js service.
- Writing eval sets as part of a feature spec for LLM-backed features.

## Source

- Issue on the web: https://www.lennysnewsletter.com/cp/203444316
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19efae6fcc0117ab)
