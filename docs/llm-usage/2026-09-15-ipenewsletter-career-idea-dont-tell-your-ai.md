---
title: "Have a Career-Making Idea? Don't Tell Your AI About It."
source: "Last Week in Plain English"
date: 2026-09-15
topic: llm-usage
tags: [ai-code-review, coding-agents, data-privacy, react-native, digest]
link: "https://ipenewsletter.substack.com/p/openai-proves-ai-labs-will-steal"
gmail_thread: "1a0a46a762660fb1"
---

## Summary

A weekly developer news roundup themed around trust. It covers the dispute over OpenAI's Navier-Stokes announcement and an outside mathematician's unpublished work, Shopify rewriting its React Native apps natively in Swift and Kotlin with an internal agent pipeline (plus Tailwind Labs joining Shopify), and Microsoft teams struggling to review a flood of AI-generated code. A recurring "AI trust audit" asks five assistants whether to choose React Native or native in 2026 and grades how current their answers are.

## Key takeaways

- Shopify's Helix breaks a React Native screen rewrite into small checkpoints, each gated by tests, visual comparison against the running app, two adversarial code reviews and human approval; the Shop app went from proof of concept to a full native rebuild in about 12 weeks.
- When agents make implementation cheap, the main argument for cross-platform frameworks (write once) weakens, but the review and verification cost moves to humans.
- Generation got faster but review did not: Microsoft's Edge extension review queue and an Exchange update were both delayed because AI output outpaced human validation; a cited survey says workers lose 6.4 of 11 saved hours a week to supervising AI, and 69% admitted shipping unverified AI work.
- Consumer AI tiers that train on user content by default are a real risk for unpublished or proprietary work; check data-use settings before pasting anything sensitive.
- Assistants often give stale answers on fast-moving choices (one cited Shopify as a reason to stay on React Native the week it left), so verify framework advice against current sources.

## Links

- [Have a Career-Making Idea? Don't Tell Your AI About It.](https://ipenewsletter.substack.com/p/openai-proves-ai-labs-will-steal) — The issue itself; linked stories (IANA tz source audit, Python fire-and-forget tasks, RubyGems malicious packages, Rust as a Tier-1 MSVC language, LibreOffice without AI) were tracking links and are omitted. (not read: from issue text)

## Packages and tools

- [Tailwind CSS](https://www.npmjs.com/package/tailwindcss) — Utility-first CSS framework; Tailwind Labs is joining Shopify and the framework stays MIT-licensed. · area: frontend-ui
- [React Native](https://www.npmjs.com/package/react-native) — Cross-platform mobile framework Shopify is moving off for its main apps. · area: frontend-ui
- [Expo](https://www.npmjs.com/package/expo) — React Native toolchain most assistants recommended as the default in the audit. · area: frontend-ui

## Worth learning next

- Checkpointed, test-gated agent workflows for large rewrites or migrations
- Review capacity planning when a team adopts coding agents
- Data-retention and training settings of the LLM tools your team uses

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/openai-proves-ai-labs-will-steal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a46a762660fb1)
