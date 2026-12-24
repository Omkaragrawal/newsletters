---
title: "AI PM at Netflix, Amazon and Meta - Here's How to Become an AI PM (Fundamentals + Job Search)"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-24
topic: engineering-career
tags: [ai-pm, product-management, rag, context-engineering, career-growth]
link: "https://www.news.aakashg.com/p/jyothi-nookula-podcast"
gmail_thread: "19d1cb19ad22db2d"
---

## Summary

A podcast with Jyothi Nookula, who has been an AI PM at Netflix, Meta and Amazon, plus a written guide to becoming an AI product manager in 2026. It sorts AI PM roles along two axes (traditional product with AI features vs AI-native product; application, platform or infrastructure layer), then covers when to use AI at all, which kind of AI fits a problem, the building blocks of an AI feature (agents vs workflows, prompts and context engineering, RAG), and a four-step job plan.

## Key takeaways

- Try in order before fine-tuning: better prompts, then context engineering, then RAG; about 80% of use cases are solved by RAG, and teams that jump to fine-tuning lose months.
- Rules beat AI when explainability is required, domain rules are explicit (tax calculation), data is scarce, or speed to MVP matters; AI fits pattern recognition in complex data, prediction from many variables, and personalisation at scale. MIT found 19 of 20 AI pilots fail, often on the wrong problem.
- "Can this be a spreadsheet with input columns and an output to predict?" If yes, start with classic ML (regression, random forests, XGBoost); use deep learning for images, audio and video; generative AI for conversation, generation and synthesis.
- Few-shot examples are the most underused production technique: 3 to 5 good and bad examples can do more than paragraphs of extra instructions.
- Overspending on AI usually means loading too much context per request (a whole catalogue to answer an order-status question); load immediate, session and knowledge context only as needed.
- Role mix: about 80% of AI PM jobs are traditional products adding AI; by layer roughly 60% application, 30% platform, 10% infrastructure. A portfolio should hold three shipped products with real users: an app, an agent and a RAG system.
- PM cultures differ: Amazon is writing-driven (PRFAQs, six-pagers), Meta experiment-driven, Netflix context-over-control.

## Links

The mail's links are tracking redirects to podcast apps, sponsors, the guest's profiles and the author's older posts (context engineering, RAG vs fine-tuning vs prompting, AI foundations for PMs); none could be resolved to a clean URL.

- [Episode and full guide (web version)](https://www.news.aakashg.com/p/jyothi-nookula-podcast) — The podcast page with the complete written guide. (not read: fetch limit)

## Packages and tools

- [XGBoost](https://github.com/dmlc/xgboost) — Gradient-boosted trees library, the example of classic ML that often beats an LLM for structured prediction. · area: ai-llm

## Worth learning next

- Practise the "rules vs ML vs LLM" decision on a real backend feature before reaching for an LLM.
- Context engineering for cost: measure tokens per request and trim what is loaded.

## Source

- Issue on the web: https://www.news.aakashg.com/p/jyothi-nookula-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1cb19ad22db2d)
