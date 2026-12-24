---
title: "my side project"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-03-20
topic: llm-usage
tags: [ai-prototyping, design-systems, ai-tools, vibe-coding]
link: "https://www.stayingahead.com/p/my-side-project"
gmail_thread: "19d0b4b5a42e8685"
---

## Summary

A hands-on test of the overhauled Google Stitch, Google Labs' prompt-to-UI tool that it calls "vibe design", published the week Figma's stock fell about 8% on the relaunch. The author runs three tests: a bill-splitting app for backpackers (four coherent screens in under 10 seconds, plus a generated design system), three parallel directions for a journaling app with live voice edits, and extracting Blinkit's design language to remix it into a calmer grocery app. Verdict: strong at first drafts and fast iteration, weaker when asked for "wild" alternatives or a web version of a mobile screen, and the design system now lives in a plain-text DESIGN.md file. A short news section points to Cursor's Composer 2, Astral joining OpenAI, and three new AI tools.

## Key takeaways

- Specific briefs (user persona plus a "vibe") produce far better Stitch output than vague ones; describing what you want is now the main skill.
- Stitch's design system is exported as DESIGN.md, a version-controllable text file any coding agent can read, which makes UI style a repo artifact like a README.
- It can run several design agents in parallel to give distinct directions, and voice edits ("make this more minimal") apply in real time.
- Weak spots: "give me 3 wild ideas" came back bland, and generating a web version of a mobile screen drifted from the original design.
- Extracting a live site's design language and remixing it works, but tends to land on designs that already exist in the market.

## Links

### News

- [Introducing Composer 2 (Cursor)](https://cursor.com/blog/composer-2) — Cursor's announcement of its second in-house coding model, which the issue lists as the week's top news. (not read: fetch limit)
- [Astral blog](https://astral.sh/blog) — Astral's blog, whose 19 March 2026 post announces that Astral (maker of uv, Ruff and ty) is joining OpenAI.
- [Poke](https://poke.com/) — An AI assistant product the issue features in its news images. (not read: fetch limit)

### Tools that caught my attention

- [InfrOS](https://infros.io/) — Designs cloud architectures to your priorities and validates them by emulation before deployment. (not read: fetch limit)
- [OctoClaw](https://octoclaw.ai/) — AI "specialists" for marketing, sales or support that connect to your tools and deliver work inside them. (not read: fetch limit)
- [Doodles AI (Prism 1.0)](https://stoodio.doodles.app/ai) — An image model trained only on Doodles' own illustrations and palettes, aimed at an eventual feature film. (not read: fetch limit)

### The review

- [Google Stitch](https://stitch.withgoogle.com/) — Google Labs' prompt or voice to high-fidelity UI tool with canvas prototyping and editable design systems. (not read: fetch limit)
- [Which AI to use for UX (Staying Ahead)](https://www.stayingahead.com/p/which-ai-to-use-for-ux) — The author's earlier comparison of AI UX tools, including the first version of Stitch. (not read: fetch limit)

## Packages and tools

- [Google Stitch](https://stitch.withgoogle.com/) — Prompt-to-UI design tool; this update adds an infinite canvas, parallel design agents, voice edits and DESIGN.md export · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor; launched its Composer 2 model · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Astral's fast Python package manager; Astral is joining OpenAI · area: build-tooling
- [InfrOS](https://infros.io/) — Cloud architecture design and pre-deployment emulation · area: devops-infra
- [OctoClaw](https://octoclaw.ai/) — Hosted AI agents for marketing, sales and support · area: ai-llm

## Worth learning next

- Try a DESIGN.md (or similar style file) in a repo and see whether a coding agent keeps UI consistent with it.
- Compare Stitch output with a hand-built component library for one admin screen in a backend project.

## Source

- Issue on the web: https://www.stayingahead.com/p/my-side-project
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0b4b5a42e8685)
