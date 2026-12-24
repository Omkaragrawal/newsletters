---
title: "How to Price AI Products: The Complete Guide for PMs"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-26
topic: engineering-career
tags: [ai-pm, pricing, unit-economics, ai-cost, ai-product]
link: "https://www.news.aakashg.com/p/how-to-price-ai-products"
gmail_thread: "19c974808cf7a979"
---

## Summary

A guide, written with an AI PM course founder, that maps the pricing of the 50 highest-valued AI startups into six models, with real numbers for more than 30 companies. It opens with Cursor's pricing backlash (a $7,225 invoice and a public apology), explains why AI pricing differs from SaaS (every request has real compute cost, so the best users are the most expensive), walks through each model and the first case study on Anthropic's tier staircase and rate limits. The Cursor, Intercom and Replit case studies, the decision tree and interview questions are paywalled.

## Key takeaways

- AI products have real marginal cost per request, so gross margins run about 20-60% versus 70-90% for classic SaaS; your heaviest users can cost tens of thousands a month on a flat plan.
- Nearly half of the companies studied mix two or three pricing models (e.g. tiered consumer plans, per-token API and a free tier); pure single-model pricing is fading.
- Credit pools are the riskiest switch: turning a predictable "500 requests a month" into variable credits that one multi-file refactor can drain caused Cursor's revolt; over-communicate any move from predictable to variable pricing.
- Per-token pricing has cliffs worth modelling: crossing a 200K-token input threshold can double the per-token rate for the whole request, while batch APIs give about 50% off for latency-tolerant work.
- Outcome-based pricing (e.g. $0.99 per AI resolution) aligns revenue with value but bills swing widely with bot quality, and it needs outcome-measurement infrastructure most categories don't have.
- Track cost per user per tier from day one: if your P90 user costs 10x your P50 user, seat pricing will need usage guardrails; design tiers around different behaviours (casual chat vs all-day coding agent), not arbitrary volume cut-offs; free-to-paid conversion under 2-3% suggests a too-generous free tier (consider a 14-day reverse trial).

## Links

- [Cursor apologizes for unclear pricing changes that upset users (TechCrunch)](https://techcrunch.com/2025/07/07/cursor-apologizes-for-unclear-pricing-changes-that-upset-users/) — Report on Cursor's June 2025 move from fixed requests to usage credits, the backlash and the CEO's apology with refunds. (not read: fetch limit)
- [Clarifying our pricing (Cursor blog)](https://cursor.com/blog/june-2025-pricing) — Cursor's own post on the June 2025 pricing change and its follow-up clarification. (not read: fetch limit)
- [AI leads a service-as-software paradigm shift (Foundation Capital)](https://foundationcapital.com/ai-service-as-software/) — The thesis that AI turns software from tools customers operate into services that own the outcome, sized at about $4.6T (roughly $2.3T in salaries plus $2.3T in outsourced services).

Other links in the email (Replit's margin swing, Anthropic's statement on heavy-user costs, an Intercom Fin cost analysis, and the newsletter's own posts on SaaS, product analytics, product metrics, reverse trials and PLG) were tracking redirects that could not be resolved and are omitted.

## Packages and tools

- [Cursor](https://cursor.com) — AI code editor whose credit-pool pricing is the main cautionary case. · area: ai-llm
- [Intercom Fin](https://www.intercom.com/fin) — AI support agent priced per resolution. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — Seat-based AI add-on example ($10 individual, $19 business, $39 enterprise per month). · area: ai-llm

## Worth learning next

- Build per-user and per-feature LLM cost tracking (tokens, model, cached vs uncached) into a Node.js service so pricing decisions rest on real P50/P90 costs.
- Usage metering and quota design: soft limits, weekly windows and clear user-facing usage displays.

## Source

- Issue on the web: https://www.news.aakashg.com/p/how-to-price-ai-products
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c974808cf7a979)
