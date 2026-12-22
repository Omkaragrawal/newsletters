---
title: "What If LLMs Were Never the Right Tool for Software?"
source: "Last Week in Plain English"
date: 2026-09-22
topic: llm-usage
tags: [classification, react-native, privacy, ai-news, coding-agents]
link: "https://ipenewsletter.substack.com/p/typesafe-jev-what-if-llms-were-the-wrong-tool-for-software"
gmail_thread: "1a0c875e9d80f870"
---

## Summary

The weekly developer roundup. Three headlines: TypeSafe's Jev, a non-generative "decision engine" that returns typed answers with probabilities instead of text; Shopify dropping React Native for native Swift and Kotlin, Expo's pushback and its SDK 58 beta with agent tooling; and a researcher's finding that OpenAI's ad infrastructure may let it recognise ChatGPT users on other sites. An "AI trust audit" then asks five assistants how to classify and route support tickets, followed by short tidbits. The sponsor slot is left out.

## Key takeaways

- Many agent steps (classify, decide if a tool call makes sense, choose, check, escalate) are decisions, not text; a typed decision model removes the parse, validate and retry code around free-text LLM output. "Cannot hallucinate" only means it cannot leave the schema; it can still choose wrong.
- The same idea appeared earlier in open source: SalesRLAgent (March 2025) skipped token generation for one output and reported 85 ms vs 3,450 ms for GPT-4.
- Shopify compared a fresh native rewrite against an old-architecture React Native app; React Native's New Architecture (default since 0.76, October 2024) removed the async JSON bridge. Shopify's own agent setup still relied on scaffolding (its Helix checkpoint system), guardrails and a fast feedback loop.
- Expo SDK 58 beta lets native modules be plain Swift or Kotlin classes (Expo Modules 2.0) and adds an experimental `@expo/agent-cli` smoke command that starts the app, screenshots it and stops, for agent feedback loops.
- The `__obi` cookie found on Chrome for Android could link ChatGPT accounts with visits to advertiser sites using OpenAI's ad tools; Safari and iOS block this, and OpenAI says it will review.
- In the audit, none of five assistants said that ticket routing is often best served by a lightweight classifier or traditional ML; only one named a purpose-built classifier (Amazon Comprehend) and another suggested fine-tuning BERT/RoBERTa or spaCy.

## Links

The email had only redirect links, so items are listed without URLs.

- TypeSafe launches Jev — the launch coverage and model page (not read: from issue text).
- SalesRLAgent (Nandakishor M) — earlier open-source model that predicts sale conversion without token generation, with public weights and dataset (not read: from issue text).
- Shopify's announcement and Expo co-founder James Ide's reply on r/reactnative — the native rewrite and the "political decision" rebuttal (not read: from issue text).
- Expo SDK 58 beta and Expo Modules 2.0 — release notes for Swift/Kotlin module classes and the agent CLI (not read: from issue text).
- Buchodi's investigation of OpenAI ad infrastructure — the `__obi` cross-site identifier research (not read: from issue text).
- Tidbits: AI personalisation patterns for low-end Android and code-switched languages; AI producing technically correct but wrong lexical search code; OpenAI's math review panel; third-party posts driving most AI-answer mentions of a SaaS product; Amazon blocking Meta's Muse agent; NVIDIA's first-party CUDA for Rust (cuda-oxide, cutile-rs); Pirate Face torrent mirror of Hugging Face models (not read: from issue text).

## Packages and tools

- [Expo](https://expo.dev/) — React Native framework; SDK 58 beta adds Expo Modules 2.0 and an experimental agent CLI · area: frontend-ui
- [React Native](https://reactnative.dev/) — Cross-platform mobile framework whose New Architecture is default since 0.76 · area: frontend-ui
- [Amazon Comprehend](https://aws.amazon.com/comprehend/) — Managed NLP classification service named as a non-LLM routing option · area: ai-llm
- [spaCy](https://spacy.io/) — NLP library suggested for a lightweight ticket classification pipeline · area: ai-llm

## Worth learning next

- Train a small text classifier on historical tickets and compare it with an LLM call on cost, latency and accuracy.
- Audit third-party cookies and ad pixels on your own product pages.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/typesafe-jev-what-if-llms-were-the-wrong-tool-for-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c875e9d80f870)
