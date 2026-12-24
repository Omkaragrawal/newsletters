---
title: "How to Design like OpenAI and Figma"
source: "Product Growth (Aakash Gupta)"
date: 2026-04-11
topic: engineering-career
tags: [ai-prototyping, product-design, codex, mcp, podcast, design-systems]
link: "https://www.news.aakashg.com/p/ed-bayes-gui-seiz-podcast"
gmail_thread: "19d7972fd1996ef5"
---

## Summary

A podcast episode and companion guide with Ed Bayes (design lead for Codex at OpenAI) and Gui Seiz (head of design at Figma) on how AI has replaced the linear sketch-wireframe-mockup-handoff pipeline with a loop between code and canvas. Designers build working prototypes in Codex, pull the running app into an editable Figma file through the Figma MCP, refine it there, then paste a component link back into Codex to update the code. The guide covers when to use canvas versus code, where the round-trip still loses fidelity, a five-step adoption plan for traditional teams, and why roles survive even as everyone can use the same tools ("total football"). Sponsor slots, the tool-bundle offer and the webinar plug are left out.

## Key takeaways

- The old design pipeline existed only because each next stage was expensive; once a prototype costs minutes, wireframes and handoff specs lose their reason to exist, and teams at OpenAI bring working prototypes, not PRDs, to reviews.
- The round-trip works best when components are well named, design tokens map one-to-one to CSS tokens, and annotations carry intent; messy files hurt agents as much as colleagues.
- Pick the tool by the question: canvas for going wide on ideas and multiplayer exploration, code for testing interactions, responsiveness and real data, both for last-mile polish.
- Still lossy: shader effects, complex CSS transitions, web-only effects and edge-case decisions that live only in code don't survive the trip to Figma.
- Adopt gradually: start with polish work (animations, loading states, string changes stuck in the backlog) before changing where design starts.
- With developers sped up far more than designers, design can become the bottleneck unless designers work in code too; the role is defined by its question (how should this feel) rather than its tools.

## Links

- Episode on Apple, Spotify and YouTube — The 54-minute conversation with screen shares of the Codex-Figma workflow. (not read: link not resolved)
- AI prototyping for PMs (Aakash Gupta) — The author's earlier guide to prototyping with AI tools as a PM. (not read: link not resolved)
- Codex PM guide (Aakash Gupta) — Decision frameworks for using Codex as a PM, also linked as the place to download Codex. (not read: link not resolved)
- Figma MCP server — The plugin installed from the Codex app that lets code and Figma files read from each other. (not read: link not resolved)
- Design systems and product strategy guides (Aakash Gupta) — Earlier issues referenced for building on a real design library and starting strategy talks with working software. (not read: link not resolved)
- Related episodes: Xinran Ma on designing with AI, a crash course in AI product design, and the Codex PM guide with Carl Vellotti — Earlier podcast episodes on the same theme. (not read: link not resolved)
- The PM guide to Bolt — Earlier issue on using Bolt for AI-built apps. (not read: link not resolved)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent; its desktop app drives the code side of the loop. · area: ai-llm
- [Figma MCP server](https://help.figma.com/hc/en-us/articles/32132100833559) — Lets agents read Figma designs and push running app screens into editable Figma files. · area: ai-llm
- [Storybook](https://storybook.js.org/) — Component workshop, mentioned as part of an AI-run Storybook-GitHub-Figma sync loop. · area: frontend-ui

## Worth learning next

- Wire up the Figma MCP with a coding agent on a small React project to see how design tokens and component names carry across.
- Think about what "prototypes, not PRDs" means for backend work: a running API mock as the artefact that aligns PM, design and engineering.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ed-bayes-gui-seiz-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7972fd1996ef5)
