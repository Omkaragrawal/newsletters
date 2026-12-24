---
title: "The non-technical PM's guide to building with Cursor | Zevi Arnovitz (Meta)"
source: "Lenny's Newsletter"
date: 2026-01-18
topic: llm-usage
tags: [cursor, ai-workflow, ai-coding, multi-model, code-review, product-management]
link: "https://www.lennysnewsletter.com/p/the-non-technical-pms-guide-to-building-with-cursor"
gmail_thread: "19bd15157ea7f186"
---

## Summary

Podcast episode with Zevi Arnovitz, a Meta product manager without an engineering background who ships real products with Cursor and now teaches his workflow to Meta engineers. The free part of the post lists the topics: his end-to-end AI build workflow, splitting work across models (Claude for planning, Gemini for UI), slash commands that store reusable prompts, a "peer review" loop where one model reviews another's code, why it may be a good time to be a junior, and how he used AI to prepare for PM interviews. The written takeaways are behind the paywall, so this note covers the outline and the referenced material only.

## Key takeaways

- Give each model the job it is best at: one model plans and writes the spec, another builds UI, instead of asking a single model to do everything.
- Turn prompts you repeat (plan, implement, review, fix) into slash commands so the workflow is consistent and cheap to rerun.
- Cross-model peer review: have a second model review the first model's diff before you accept it; different models catch different mistakes.
- The episode frames today's AI tools as an advantage for juniors and non-engineers who build visible proof of work, even in a tight job market.

## Links

### Referenced episodes and posts

- [Becoming a super IC (Tal Raviv)](https://www.lennysnewsletter.com/p/the-super-ic-pm-tal-raviv) — Earlier episode on 12 years as a PM individual contributor and the personal productivity systems behind it. (not read: fetch limit)
- [Inside Bolt (Eric Simons)](https://www.lennysnewsletter.com/p/inside-bolt-eric-simons) — How StackBlitz's Bolt went from near-death to about $40M ARR in five months. (not read: fetch limit)
- [Building Lovable (Anton Osika)](https://www.lennysnewsletter.com/p/building-lovable-anton-osika) — Lovable reaching $10M ARR in 60 days with 15 people. (not read: fetch limit)
- [Everyone should be using Claude Code more](https://www.lennysnewsletter.com/p/everyone-should-be-using-claude-code) — Lenny's post on non-coding uses of Claude Code. (not read: fetch limit)
- [The rise of Cursor (Michael Truell)](https://www.lennysnewsletter.com/p/the-rise-of-cursor-michael-truell) — Cursor's CEO on how the tool grew to about $300M ARR. (not read: fetch limit)
- [Linear's secret to building beloved B2B products (Nan Yu)](https://www.lennysnewsletter.com/p/linears-secret-to-building-beloved-b2b-products-nan-yu) — Linear's head of product on its product approach. (not read: fetch limit)
- [Behind the product: Replit (Amjad Masad)](https://www.lennysnewsletter.com/p/behind-the-product-replit-amjad-masad) — Replit's CEO on building the agentic coding platform. (not read: fetch limit)
- [The Base44 bootstrapped startup success story (Maor Shlomo)](https://www.lennysnewsletter.com/p/the-base44-bootstrapped-startup-success-story-maor-shlomo) — A solo founder's $80M exit six months after launch. (not read: fetch limit)
- [Everyone's an engineer now (Guillermo Rauch)](https://www.lennysnewsletter.com/p/everyones-an-engineer-now-guillermo-rauch) — Vercel's CEO on v0 and making many more people builders. (not read: fetch limit)
- [The definitive guide to mastering analytical thinking interviews](https://www.lennysnewsletter.com/p/the-definitive-guide-to-mastering-f81) — Interview prep guide for PM analytical rounds, relevant to how Zevi prepared with AI. (not read: fetch limit)
- [AI tools are overdelivering: results from our AI productivity survey](https://www.lennysnewsletter.com/p/ai-tools-are-overdelivering-results-c08) — Lenny's large survey on how much time AI tools save. (not read: fetch limit)
- [Building AI Apps: From Idea to Viral in 30 Days](https://www.youtube.com/watch?v=j2w4y7pDi8w) — YouTube video cited as an influence on Zevi's building approach. (not read: failed)
- [Cursor Composer](https://cursor.com/blog/composer) — Cursor's announcement of its own fast agentic coding model. (not read: fetch limit)
- [Cursor Browser mode](https://cursor.com/docs/agent/browser) — Docs for letting the Cursor agent drive a browser to check UI changes. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com) — AI code editor at the centre of the workflow. · area: ai-llm
- [Claude](https://claude.ai) — Used for planning and specs in the workflow. · area: ai-llm
- [Google Antigravity](https://antigravity.google) — Google's agent-first IDE, mentioned as an alternative. · area: ai-llm
- [Grok](https://grok.com) — xAI's model, one of the models in the mix. · area: ai-llm
- [Bun](https://bun.com) — JavaScript runtime and toolkit used in his builds. · area: runtime
- [zustand](https://www.npmjs.com/package/zustand) — Small React state-management library used in his apps. · area: frontend-ui
- [Bolt](https://bolt.new) — Browser-based AI app builder. · area: ai-llm
- [Lovable](https://lovable.dev) — Prompt-to-app builder. · area: ai-llm
- [Replit](https://replit.com) — Cloud IDE with an app-building agent. · area: ai-llm
- [Base44](https://base44.com) — No-code AI app builder. · area: ai-llm
- [v0](https://v0.app) — Vercel's UI and app generator. · area: ai-llm
- [Linear](https://linear.app) — Issue tracker used to organise work. · area: utilities
- [Wispr Flow](https://wisprflow.ai) — Voice dictation used to write prompts faster. · area: utilities
- [Zapier](https://zapier.com) — Workflow automation service. · area: utilities
- [Airtable](https://www.airtable.com) — Spreadsheet-database used as a lightweight backend. · area: databases-orms
- [Loom](https://www.loom.com), [Cap](https://cap.so), [Supercut](https://supercut.ai) — Screen-recording tools for sharing demos. · area: utilities

## Worth learning next

- Writing your own slash commands or skills for a plan, implement, review loop in Claude Code or Cursor.
- Setting up a second-model review step (for example a different model reviewing each diff) in a Node.js repo.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/the-non-technical-pms-guide-to-building-with-cursor
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd15157ea7f186)
