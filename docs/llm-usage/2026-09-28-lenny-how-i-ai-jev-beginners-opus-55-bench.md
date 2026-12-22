---
title: "How I AI: Jev for beginners + I left Claude for months, Opus 5.5 brought me back + Opus 5.5 vs. GPT-6 Sol bench"
source: "Lenny's Newsletter (How I AI)"
date: 2026-09-28
topic: llm-usage
tags: [model-selection, classification, ai-coding, model-evaluation, cost]
link: "https://www.lennysnewsletter.com/p/how-i-ai-jev-for-beginners-i-left"
gmail_thread: "1a0e895c708b9c90"
---

## Summary

A weekly roundup of three How I AI episodes. First, using Jev, a decision model that returns categories, scores and probabilities instead of text, to cheaply classify and cluster large datasets (1,700 PRs for 9 cents, local coding-agent session logs, 4,500 YouTube comments), then handing only the important clusters to a frontier model. Second, a hands-on review of Claude Opus 5.5 across long agent runs, frontend prototyping, SVGs, computer use and video editing. Third, a blind "taste test" bench comparing Opus 5.5, GPT-6 Sol, GPT-6 Astra and others across eight task types with an AI judge.

## Key takeaways

- Before building, ask where a pipeline only needs a decision (classify, route, rank, filter); a decision model with no output-token cost can do that at a fraction of LLM cost, then a frontier model handles the few cases that need reasoning.
- Claude Code and Codex keep past sessions locally; classifying them shows where your AI usage really goes.
- Cross-model review (two models checking each other's PRs) catches issues either misses alone.
- Long silent agent runs feel slow even when they aren't; some progress narration improves perceived latency.
- Optimise prompt caching before agonising over model choice; route by price and task type.
- A human judge and an AI judge can disagree because they measure different things (enjoyment vs correctness and structure); keep both.

## Links

- [Jev: AI Data Analysis and Product Insights](https://www.chatprd.ai/how-i-ai/jev-ai-data-analysis-product-insights) — write-up of the Jev episode (not read: from issue text).
- [Jev GitHub PR Analysis](https://www.chatprd.ai/how-i-ai/workflows/jev-github-pr-analysis) — workflow for clustering pull requests (not read: from issue text).
- [Jev YouTube Comment Analysis](https://www.chatprd.ai/how-i-ai/workflows/jev-youtube-comment-analysis) — sentiment and idea mining over comments (not read: from issue text).
- [Jev Multi-Model Product Insights](https://www.chatprd.ai/how-i-ai/workflows/jev-multi-model-product-insights) — decision model plus frontier model pipeline (not read: from issue text).
- [Claude Opus 5.5 Review](https://www.chatprd.ai/how-i-ai/claude-opus-5-5-review) — the Opus 5.5 test write-up (not read: from issue text).
- [Claude Opus 5.5 SVG Illustrations](https://www.chatprd.ai/how-i-ai/workflows/claude-opus-5-5-svg-illustrations) — SVG character workflow (not read: from issue text).
- [Claude Opus 5.5 Frontend Prototypes](https://www.chatprd.ai/how-i-ai/workflows/claude-opus-5-5-frontend-prototypes) — frontend prototyping workflow (not read: from issue text).
- [Opus 5.5 vs. GPT-6 Sol Blind Test](https://www.chatprd.ai/how-i-ai/opus-5-5-vs-gpt-6-sol-blind-test) — the eight-category blind bench (not read: from issue text).
- [AI Inbox Triage and Email Drafts](https://www.chatprd.ai/how-i-ai/workflows/ai-inbox-triage-email-drafts) — inbox triage workflow (not read: from issue text).
- [Blind Test AI Models](https://www.chatprd.ai/how-i-ai/workflows/blind-test-ai-models) — how to run your own blind model comparison (not read: from issue text).
- [AI SVG Icon Generation](https://www.chatprd.ai/how-i-ai/workflows/ai-svg-icon-generation) — SVG icon workflow (not read: from issue text).

## Worth learning next

- Building a small private eval set for your own tasks and scoring models blind.
- Two-stage pipelines: cheap classifier first, expensive reasoning model only on the filtered set.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-jev-for-beginners-i-left
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e895c708b9c90)
