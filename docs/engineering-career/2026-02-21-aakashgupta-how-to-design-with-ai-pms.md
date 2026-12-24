---
title: "How to Design with AI | The Complete Guide for PMs with Xinran Ma"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-21
topic: engineering-career
tags: [ai-prototyping, product-management, ai-tools, product-design, prompt-design]
link: "https://www.news.aakashg.com/p/xinran-ma-podcast"
gmail_thread: "19c7d97482b5d1f3"
---

## Summary

Podcast write-up with Xinran Ma (Design with AI newsletter) on how product people can design and prototype with AI. It maps AI design into five areas (prompting, ideation, design and prototyping, workflows, staying conscious), then walks through two live workflows: exploring divergent variants of an existing screen in Google Stitch and exporting to Google AI Studio, and going from a blank idea to a clickable prototype via a custom GPT spec, a Claude mock run and Lovable. It ends with a tool-by-use-case stack, a four-layer test for whether an AI design is good, and how the design workflow has gone from linear to parallel.

## Key takeaways

- Write a short front-end-only Markdown spec first (screens, components, interactions; no backend, metrics or personas), check it cheaply in one model, and only then spend credits in the prototyping tool; a bad result usually means a bad spec.
- Leave login and signup out of early prototypes: they don't test the core user problem and are easy to add later.
- Judge an AI design on four layers: visuals, whether it solves the user's problem (test with users), design principles such as contrast, screen readers, keyboard navigation and touch targets, and whether engineers can build it on your stack.
- Use 2 to 4 well-chosen references (screenshot, design-system component, code snippet) per prompt; too many references dilute the output.
- Tool fit: a custom GPT for prompts, Lovable or v0 for polished prototypes, Magic Patterns for many variations, Google AI Studio as the free option, Cursor when you need a real backend and data.
- The workflow is now parallel: rough prototype, stakeholder alignment, then detail, instead of sketch, wireframe, mockup and prototype in sequence.

## Links

- [Design with AI (Xinran Ma's newsletter)](https://designwithai.substack.com) — Xinran's newsletter on AI tools and workflows for product design, the source of the mind map and workflows in this episode. (not read: fetch limit)
- [AI prototyping guide](https://www.aakashg.com/ai-prototyping/) — Aakash's earlier guide to AI prototyping tools and how PMs can use them. (not read: fetch limit)
- [AI Prototype to Production](https://www.news.aakashg.com/p/ai-prototype-to-production) — Follow-up post on taking an AI-built prototype towards a production product. (not read: fetch limit)
- [Advanced Guide to AI Prototyping with Sachin Rekhi](https://www.aakashg.com/ai-prototyping-mastery-sachin-rekhi/) — Related episode with Reforge's Sachin Rekhi on advanced prototyping workflows. (not read: fetch limit)

## Packages and tools

- [Google Stitch](https://stitch.withgoogle.com) — AI UI design tool; its creative-range slider generates wide design variants from a screenshot. · area: frontend-ui
- [Google AI Studio](https://aistudio.google.com) — Free Gemini workspace that turns an exported design into an interactive, multi-screen prototype. · area: ai-llm
- [Lovable](https://lovable.dev) — Prompt-to-app builder that turns a Markdown spec into a clickable React prototype. · area: frontend-ui
- [v0](https://v0.app) — Vercel's prompt-to-UI builder; more restrained style and code editing on the free plan. · area: frontend-ui
- [Magic Patterns](https://www.magicpatterns.com) — Generates several distinct visual variations of a design quickly. · area: frontend-ui
- [Cursor](https://cursor.com) — AI code editor for full-stack prototypes with real databases and APIs. · area: ai-llm

## Worth learning next

- Prototyping internal admin or ops tools for a Node.js backend with Lovable or v0, then hardening the generated code.
- Accessibility basics (contrast ratios, keyboard navigation, ARIA) to review AI-generated UIs.

## Source

- Issue on the web: https://www.news.aakashg.com/p/xinran-ma-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7d97482b5d1f3)
