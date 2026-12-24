---
title: "I Think a Lot of Developers Are Quietly Grieving the Old Internet - DEV Digest"
source: "DEV Community Digest"
date: 2026-03-20
topic: engineering-career
tags: [dev-digest, technical-debt, ai-coding, spec-driven-development, agent-skills]
link: ""
gmail_thread: "19d077823d1e739e"
---

## Summary

A DEV Community digest with seven picks. The lead post is an essay on developers missing the older, handmade web of personal sites and forums as AI-polished content multiplies. The most useful technical picks are a post naming three kinds of AI-made tech debt (cognitive, verification and architectural), and a Claude Code skill that turns a short feature description into a spec with every unstated decision flagged as an assumption. The rest are a career story, a music thread, Meme Monday, and DEV's weekly top 7, whose picks include structured LLM output and building your own framework in the agent era.

## Key takeaways

- AI coding can create three debts at once: cognitive (code shipped faster than anyone understands it), verification (diffs approved without being read) and architectural (code that works but breaks the design).
- One team's velocity spike ended in a three-week feature freeze because nobody could safely change the AI-written code; a useful merge test is "could the author debug this at 2am?"
- Treat AI output with the scrutiny you'd give a junior developer, and add "do we share an understanding of this code?" to retrospectives.
- A spec-writing skill that marks every decision you didn't state as `[ASSUMPTION]` and ranks them lets you fix wrong guesses before the agent writes code.
- For structured LLM output, use tool calling for actions, schema enforcement for data, and still validate on the backend.

## Links

- [I think a lot of developers are quietly grieving the old internet](https://dev.to/the_nortern_dev/i-think-a-lot-of-developers-are-quietly-grieving-the-old-internet-3d8) — Developers miss the messy web of personal blogs and forums made out of care; AI has multiplied slick but hollow content, and developers add to it by optimising their own work for reach.
- [The email that nearly stopped me from becoming a developer](https://dev.to/sylwia-lask/the-email-that-nearly-stopped-me-from-becoming-a-developer-3n77) — A WeCoded challenge story about a discouraging email early in the author's path into development. (not read: fetch limit)
- [What's in your headphones when you code?](https://dev.to/ben/whats-in-your-headphones-when-you-code-51i4) — A community thread on music and podcasts while coding. (not read: fetch limit)
- [AI is creating a new kind of tech debt](https://dev.to/harsh2644/ai-is-creating-a-new-kind-of-tech-debt-and-nobody-is-talking-about-it-3pm6) — Names cognitive, verification and architectural debt from AI coding, with a team that froze features for three weeks, and gives review and retro practices to counter it.
- [Meme Monday](https://dev.to/ben/meme-monday-cc9) — DEV's weekly humour thread. (not read: fetch limit)
- [Top 7 featured DEV posts of the week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5pn) — Editors' picks: a swipe-to-discover GitHub app and its API limits, "Drift to Determinism" for AI coding, reverse-engineering an API into two npm packages with Claude Code, AI emitting binaries (impractical), why asking an LLM for JSON isn't enough, building your own framework anyway, and the risk of quieter public knowledge sharing for future AI training.
- [I built a skill that writes your specs for you](https://dev.to/dannwaneri/i-built-a-skill-that-writes-your-specs-for-you-1o2n) — spec-writer, an Agent Skills-compatible skill that drafts a full spec from a short description and lists unstated decisions as prioritised assumptions, based on Julián Deangelis's spec-driven development method.

## Packages and tools

- [spec-writer](https://github.com/dannwaneri/spec-writer) — Agent skill (Claude Code, Cursor, Gemini CLI) that generates feature specs and flags assumptions · area: ai-llm

## Worth learning next

- Try a spec-first flow for one backend feature: have the agent list its assumptions, correct them, then generate code.
- Add a "can I debug this?" check to your PR template for AI-written changes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d077823d1e739e)
