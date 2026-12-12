---
title: "Bicycle gears, governance fences, and weekly readings!"
source: "Refactoring"
date: 2026-10-26
topic: engineering-career
tags: [governance, guardrails, ai-adoption, engineering-culture, abstraction]
link: "https://refactoring.fm/p/bicycle-gears-governance-fences-and"
gmail_thread: "1a177b20bc604418"
---

## Summary

A Monday Ideas edition with two short ideas and three recommended readings. The first idea argues that good AI governance speeds teams up rather than slowing them down, as a fence on a playground lets children explore more. The second is a product design lesson: expose understandable primitives (numbered gears) instead of hiding them behind modes, so people can combine them in new situations. The readings cover Amazon's writing culture after AI, care in product design, and how to be more ambitious with AI models. The issue is sponsored by a vendor's AWS VPC traffic-inspection template.

## Key takeaways

- A 2006 playground study found children used more space when there was a fence: clear boundaries make people feel free to explore inside them.
- Strict guardrails for AI coding agents allow giving them bigger tasks and letting them ship more.
- A late-2025 Google Cloud / CSA study reported agentic AI adoption of 46% with full governance, 25% with partial governance and 12% where governance was still in development (correlation, not causation).
- Labelling bicycle gears as modes ("gravel", "uphill") fails on uphill gravel; hiding the underlying model stops users from building the mental model they need for new cases.
- Malleable software means a small set of well-taught primitives that recombine; Notion's blocks also let agent instructions be ordinary Notion pages.
- Reading notes: a long-time Amazon engineer argues a six-page memo no longer proves clear thinking once AI can write it; another reading suggests asking AI to keep apps crash-free rather than fix single crashes, which means giving it crash reports and machines to reproduce bugs.

## Links

- [Introducing Tolaria for mobile](https://refactoring.fm/p/introducing-tolaria-mobile) — Announces an iOS app for Tolaria with a Markdown editor and Git support, plus a cloud dev environment and faster CI, with a web version planned.
- [Getting started with AI governance](https://refactoring.fm/p/getting-started-with-ai-governance) — Primer on governing people, agents, data and actions, arguing that clear boundaries give teams the confidence to use AI more widely, backed by a Google Cloud study on adoption. (not read: paywall)
- [The Rise of Malleable Software with Geoffrey Litt](https://refactoring.fm/p/the-rise-of-malleable-software-with) — Podcast episode 67 with Notion design engineer Geoffrey Litt on malleable software, progressive disclosure, Notion's AI agent platform and design engineers shipping code.
- [On the Death of Amazon's Writing Culture](https://alifeengineered.substack.com/p/on-the-death-of-amazons-writing-culture) — Steve Huynh, after nearly twenty years at Amazon, argues that AI-written memos have turned the company's narrative-document habit from a sign of clear thinking into a liability.
- [Someone behind the software](https://karrisaarinen.com/posts/someone-behind-the-software/) — Karri Saarinen argues that good products carry the taste and values of the people who build them, and worries that software is becoming a pile of features without a coherent point of view.
- [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) — Felix Rieseberg describes four kinds of ambition when working with Claude (speed, altitude, depth and range), with example prompts, and links ambition to self-efficacy.

## Packages and tools

- [Notion](https://www.notion.com) — Workspace app whose block primitives are the example of malleable software, and where agent instructions can be ordinary pages · area: utilities
- [Tolaria](https://refactoring.fm/p/introducing-tolaria-mobile) — Luca's Markdown and Git-based app, now with an iOS client · area: utilities

## Worth learning next

- Define explicit guardrails (allowed commands, test gates, review rules) for coding agents working on your Node.js services.
- Designing internal APIs and platform tools around small composable primitives instead of preset modes.

## Source

- Issue on the web: https://refactoring.fm/p/bicycle-gears-governance-fences-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a177b20bc604418)
