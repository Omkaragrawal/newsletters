---
title: "Why SaaS freemium playbooks don’t work in AI, and what to do instead"
source: "Lenny's Newsletter"
date: 2026-05-05
topic: engineering-career
tags: [ai-pricing, ai-product, unit-economics, growth, monetization]
link: "https://www.lennysnewsletter.com/p/why-saas-freemium-playbooks-dont"
gmail_thread: "19df844de8663b23"
---

## Summary

Guest author Vikas Kansal, who leads product for Google's AI subscriptions, explains why the SaaS freemium playbook (give away basics, gate the best features) breaks for AI: every free request burns GPU or TPU time, and the free tier is often good enough that nobody upgrades. He proposes three gating pillars that align what users value with what costs money, then starts on conversion and retention tactics. The email version is cut off partway through the conversion section (paid content).

## Key takeaways

- Gate usage intensity, not model intelligence: Google moved from one $20 "best model" tier to Plus, Pro and Ultra tiers sized by volume and context window (up to 1M tokens), which fixed both weak upgrades and power users' terrible unit economics.
- Prepaid usage tiers avoid AWS-style bill shock that consumers hate; Midjourney's Fast (priority GPU hours) versus Relax (queued, unlimited) mode sells speed, not better output.
- Gate outcomes: put the paywall in front of features that collapse multi-step work into one action, such as agentic browsing that fills forms and books things; sell hours saved, not answers. Intercom Fin charges per confirmed resolution.
- Gate the heaviest compute modalities (real-time world models, cinematic video) at the top tier; users accept that these are premium, and it prevents capacity crunches.
- Users must feel the "magic" before paying, so keep enough free to reach the aha moment fast; AI subscriptions churn more than SaaS because habits are still forming, so the ecosystem around tiers (conversion nudges, retention, cost to serve) matters.

## Links

- [The new era of browsing: Putting Gemini to work in Chrome](https://blog.google/products-and-platforms/products/chrome/gemini-3-auto-browse/) — Google's launch of Chrome auto browse, the Gemini agent that navigates sites and completes tasks, used here as an outcome-gated premium feature. (not read: fetch limit)
- [Midjourney GPU Speed (Fast, Relax, Turbo)](https://docs.midjourney.com/docs/fast-relax) — Midjourney docs on paying for priority GPU time versus queued generation. (not read: fetch limit)
- [Fin AI Agent pricing](https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-pricing) — Intercom's outcome-based pricing for its Fin support agent, charged per resolution. (not read: fetch limit)
- Other links in the issue (Elena Verna, Google AI plans, Sierra, NotebookLM) are behind tracking redirects and could not be resolved.

## Packages and tools

- [NotebookLM](https://notebooklm.google.com) — Google research notebook with the audio overview "podcast" feature, cited as a free-tier hook. · area: ai-llm
- [Intercom Fin](https://fin.ai) — AI customer-service agent priced per resolution. · area: ai-llm
- [Sierra](https://sierra.ai) — Customer-service agent platform with outcome-based pricing. · area: ai-llm
- [Midjourney](https://www.midjourney.com) — Image model with Fast and Relax GPU modes. · area: ai-llm

## Worth learning next

- Metering and quota design for an AI feature in a Node.js backend: per-user token budgets, tiered limits and queue-based "relax" processing.
- Cost-to-serve modelling: which endpoints or modalities drive GPU spend, and gate those.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/why-saas-freemium-playbooks-dont
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df844de8663b23)
