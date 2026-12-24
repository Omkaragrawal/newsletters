---
title: "I faced off the AI prototyping tools, and added the winner to my bundle"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-16
topic: engineering-career
tags: [ai-prototyping, vibe-coding, product-management, ai-coding]
link: "https://www.news.aakashg.com/p/ai-prototyping-tools-2026"
gmail_thread: "19e2d71f5f728cbd"
---

## Summary

Aakash Gupta re-runs his AI prototyping comparison for May 2026, pitting Bolt.new, v0, Lovable and Replit against the same detailed PM spec: adding conversational AI search to Yelp's homepage, then three follow-up iterations (group decision mode, cross-session memory, and hardening against stale or fabricated data). He opens with the market numbers behind the category and a list of other tools worth knowing (Dazl, Base44, Reforge Build, Claude Artifacts, Firebase Studio, Figma Make). Bolt wins on brand fidelity and spec adherence; the post also promotes Bolt codes in his paid bundle. The expert workflows, decision framework, common mistakes and a downloadable skill file are paywalled.

## Key takeaways

- A good prototyping prompt reads like a real spec: the problem with data (67% of dinner queries are multi-constraint), what must not change, exact interaction details, design constraints (one brand colour only on active states, 44px tap targets) and edge cases (no matches, off-topic queries, loading shimmer). That level of detail is what separated the outputs.
- Results: Bolt was fastest (3 min) and the only tool that kept the real brand and nav, and it inferred the "verify before going" data-trust idea before being asked; v0 made the search the whole page with no brand; Lovable wrote the warmest copy but merged sections into the wrong product surface; Replit used real restaurant names but rebranded the logo and kept a duplicated review through every iteration.
- One-line fit: Bolt for fast full-stack iteration, v0 for front-end polish on Vercel, Lovable for non-technical users wanting a finished page, Replit for internal tools needing a built-in database and auth.
- The third iteration is a useful pattern for any AI feature spec: show a data-freshness indicator per result (verified under 30 days, 30 to 90, older), say "I don't know" instead of fabricating, and add a one-tap "report incorrect info" loop; the stress test cited 31% of answers including a closed restaurant and 18% confidently wrong.
- Market snapshot: Lovable at $400M ARR (from $100M eight months earlier, about $2.7M revenue per employee), Replit at a $9B valuation with $240M 2025 revenue, Bolt at $40M ARR in five months via browser-native WebContainers, v0 at 4M+ users and now with Git, a code editor and database connectivity.
- If your company already uses Google, Microsoft or Figma, check the bundled tool (Firebase Studio, Figma Make) before buying another.

## Links

- The post's links (Replit and Base44 news, his podcast interviews with the Bolt CEO, v0's CPO, the Wix co-founder and Magic Patterns' CEO, his earlier AI prototyping guide with Colin Matthews, the Base44 production guide, and each tool's final prototype) are all Substack redirects; the post's own text above was read in full. (not read: failed)
- [The PM's Complete Guide to Bolt.new (earlier note)](../engineering-career/2026-04-01-aakashgupta-pm-complete-guide-bolt-new.md) — Earlier deep dive on using Bolt as a PM.
- [How to AI Prototype Well, masterclass with Nadav Abrahami (earlier note)](../engineering-career/2026-02-28-aakashgupta-how-to-ai-prototype-well-nadav-abrahami.md) — The Dazl and Wix co-founder's prototyping workflow referenced here.

## Packages and tools

- [Bolt.new](https://bolt.new/) — Browser-based full-stack AI app builder on WebContainers; won this bakeoff. · area: ai-llm
- [v0](https://v0.app/) — Vercel's AI UI and app builder, now with Git, code editor and database connectivity. · area: ai-llm
- [Lovable](https://lovable.dev/) — AI app builder aimed at non-technical users. · area: ai-llm
- [Replit](https://replit.com/) — Cloud IDE and AI agent with built-in database and auth. · area: ai-llm
- [Dazl](https://dazl.dev/) — AI prototyping tool with a strong visual editor that builds server-side apps. · area: ai-llm
- [Base44](https://base44.com/) — AI builder for full apps; acquired in an $80M solo-founder exit. · area: ai-llm
- [Figma Make](https://www.figma.com/make/) — Figma's AI prototyping that uses your existing design system. · area: frontend-ui
- [WebContainers](https://webcontainers.io/) — StackBlitz's in-browser Node.js runtime that powers Bolt. · area: runtime

## Worth learning next

- Writing feature specs (with edge cases and data-trust rules) that an AI builder or coding agent can follow without drift.
- How WebContainers run Node.js in the browser, and what that means for dev tooling speed.
- Designing AI features that admit uncertainty: freshness signals, refusals and feedback loops.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ai-prototyping-tools-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e2d71f5f728cbd)
