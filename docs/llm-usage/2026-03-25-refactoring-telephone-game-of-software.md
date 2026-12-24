---
title: "The Telephone Game of Software"
source: "Refactoring"
date: 2026-03-25
topic: llm-usage
tags: [ai-assisted-coding, spec-driven-development, prd, ai-workflow, code-review]
link: "https://refactoring.fm/p/the-telephone-game-of-software"
gmail_thread: "19d242adbc801820"
---

## Summary

Luca Rossi, writing with Amelia Wattenberger (Augment Code, creator of the Intent workspace), frames software development as a chain of translations from intent to code: product intent, product spec, UI/UX design and onward to code, each step able to drift from what was wanted. AI coding makes this explicit because new words like "context" and "intent" now name what must survive each hop. The free part of the email covers the framing and the first steps of the chain using his own example (adding split panes to an editor he is building); the rest of the agenda (building good "platform" at each step, keeping artifacts at the right altitude, using the product to improve understanding) is cut off in the email.

## Key takeaways

- Treat each artifact (one-line intent, PRD, design, code) as a translation with its own error rate; many engineering practices exist mainly to reduce that error, and AI agents make the losses more visible, not less.
- Even a one-line intent like "add split panes" hides decisions (trigger, button, shortcuts, drag behaviour between panes); a spec that answers them wrongly can be legitimate yet derail the feature, so check specs against the original intent, not only for completeness.
- Open questions for AI-era workflows: how big specs should be up front, whether human code review stays, and who checks which hop and how often.
- Match the artifact you inspect to the level you care about: review intent and specs where agents generate the code, rather than reading every line.

## Links

- [Telephone game](https://en.wikipedia.org/wiki/Telephone_game) — The children's game where a message whispered along a line gets distorted, used as the article's central metaphor. (not read: fetch limit)

## Worth learning next

- Try a spec-driven loop with a coding agent: write a one-paragraph intent, have the agent draft the spec, review the spec only, then let it implement and compare the result with the intent.
- Read about "comprehension debt" and how teams keep understanding of agent-written code.

## Source

- Issue on the web: https://refactoring.fm/p/the-telephone-game-of-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d242adbc801820)
