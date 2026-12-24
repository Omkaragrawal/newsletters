---
title: "OpenAI Has the Best Model (Again)"
source: "AI by Aakash"
date: 2026-07-17
topic: llm-usage
tags: [gpt-5-6, prompting, chatgpt, codex, model-selection, token-cost]
link: "https://www.aibyaakash.com/p/gpt-5-6-setup-guide"
gmail_thread: "19f6d01cf0f8d91d"
---

## Summary

A practical guide to OpenAI's GPT-5.6 release (July 9), which merged ChatGPT and Codex into one app with Chat, Codex and a new delegate-and-walk-away "Work" tab. It explains the three model tiers (Sol, Terra, Luna), which thinking level to use, the settings that quietly burn usage limits (Ultra and fast mode), and OpenAI's new prompting advice that shorter, outcome-first prompts now work better. The news section covers cheaper rival models (Grok 4.5, Meta's Muse Spark 1.1, Thinking Machines' Inkling), Apple suing OpenAI over trade secrets, a Claude Code in-app browser and Artifacts upgrade, and Demis Hassabis's AGI essay.

## Key takeaways

- OpenAI's own tests found leaner GPT-5.6 prompts scored 10 to 15 percent better on 41 to 66 percent fewer tokens: describe the destination, stop prescribing the route.
- Keep in every prompt: the outcome first, what "done" looks like, hard limits, and an explicit stop point; cut repeated rules, step-by-step directions for known tasks, "be concise", vague personality asks and contradictory rules.
- Newer models keep going past the task, so the extra instruction they need is a brake ("stop here and show me"), not more detail.
- Model tiers: Sol for hard, long tasks; Terra matches GPT-5.5 on everyday work at half the price; Luna is the cheap tier. Medium thinking for most work, High for truly hard problems.
- Ultra runs four max-effort copies that can spawn more, each billed separately (one user burned a 5-hour allowance in 20 minutes); fast mode bills a multiple for the same answer. Avoid both for now.
- If you build products, run the new cheap models (Grok 4.5 at $2/$6 per million tokens, Muse Spark about 75% cheaper) through your evals; the price gaps are now large.
- A fine-tunable open base (Inkling) is the route Bridgewater-style teams use to beat frontier models on narrow domain tasks.

## Links

- [Prompting guidance for GPT-5.6](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6) — OpenAI's guide for the new models: shorter, outcome-focused prompts, fewer repeated rules, and explicit stopping conditions; found by search because the email link is a redirect. (not read: fetch limit)
- [Thinking Machines launches open-weight Inkling foundation model (HPCwire)](https://www.hpcwire.com/aiwire/2026/07/16/thinking-machines-launches-open-weight-inkling-foundation-model-for-fine-tuning/) — Coverage of Mira Murati's lab releasing its first from-scratch model as an open base meant for fine-tuning rather than topping leaderboards; found by search. (not read: fetch limit)
- [A Framework for Frontier AI and the Dawning of a New Age](https://demishassabis.substack.com/p/a-framework-for-frontier-ai-and-the-dawning-of-a-new-age) — Demis Hassabis's long essay arguing AGI may be a few years away and calling for frontier AI standards; found by search. (not read: fetch limit)
- [v0 Design Systems 2.0 docs](https://v0.app/docs/design-systems-2) — v0 can import components from GitHub, npm, Figma and Storybook so generated apps use your real design system; found by search. (not read: fetch limit)
- Grok 4.5 pricing, Meta's Muse Spark 1.1, Apple's lawsuit against OpenAI, Claude Code's in-app browser and Artifacts public links and multiplayer editing, ChatGPT Sites, the Atlas browser shutdown and Computer Use are covered through redirect links only; no clean article URL was found. (not read: fetch limit)

## Packages and tools

- [ChatGPT Codex](https://openai.com/codex/) — OpenAI's coding agent, now a tab in the merged ChatGPT app alongside the new Work agent. · area: ai-llm
- [v0](https://v0.app/) — Vercel's app generator; Design Systems 2.0 imports your own components. · area: frontend-ui
- [Claude Code](https://www.anthropic.com/claude-code) — Gained an in-app browser to open and click through docs or your app while working. · area: ai-llm

## Worth learning next

- Rewrite your longest saved prompt with the keep/cut lists, removing one instruction at a time and re-running to see what actually matters.
- Set up a small eval harness so new cheap models can be compared on your own backend tasks.

## Source

- Issue on the web: https://www.aibyaakash.com/p/gpt-5-6-setup-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6d01cf0f8d91d)
