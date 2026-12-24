---
title: "Gemini Gem Masterclass From the Creator Lisa Huang"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-06
topic: engineering-career
tags: [ai-pm, ai-agents, ai-evals, context-engineering, career]
link: "https://www.news.aakashg.com/p/lisa-huang-podcast"
gmail_thread: "19cbff42db3f10ca"
---

## Summary

A podcast write-up with Lisa Huang, who created Gemini Gems at Google, built the first assistant for Meta's Ray-Ban glasses and now leads product at Xero. It argues for persistent, context-loaded assistants (Gems, Claude Projects, custom GPTs) instead of starting every chat from scratch, and walks through building one. The second half covers building accurate agents in high-stakes domains, a three-layer way to measure agents, how the PM role is shifting toward building, and how to break into AI product work.

## Key takeaways

- Measure agents in order: quality first (evals, human annotators, LLM judges together), then product metrics (adoption, retention, CSAT), then business impact; skipping the first layer means measuring on sand.
- For accurate agents in finance, legal or health, map tasks and the acceptable accuracy at each step, and use a hybrid design: LLMs where judgment helps, deterministic code where reliability matters.
- Proprietary data (transactions, interaction history) is what separates useful agents from generic ones.
- Build a persistent assistant with a full page of instructions plus uploaded context docs, then iterate; vague instructions are the most common mistake. Gems only use their instructions and files, so update those as context changes.
- On wearables, weight, battery, privacy and bystanders constrain design; on-device inference will win as models shrink because privacy matters more on a device you wear.
- PM work is moving toward hybrid builder roles; product judgment stays valuable while PRDs, mocks and data pulls get automated.

## Links

- [Episode on YouTube](https://www.youtube.com/watch?v=HnIbYsXdJ1Y&t=1693s) — Video of the 52-minute conversation (not read: failed)
- [Episode on Apple Podcasts](https://podcasts.apple.com/in/podcast/gemini-gem-masterclass-from-the-creator-lisa-huang/id1763555775?i=1000753462168) — Audio version (not read: fetch limit)
- [Full transcript](https://www.aakashg.com/gemini-gems-meta-ray-ban-ai-and-building-agents-at-scale-with-lisa-huang/) — Transcript of the episode (not read: fetch limit)
- [AI PM learning roadmap](https://www.news.aakashg.com/p/ai-pm-learning-roadmap) — Earlier post on the path to an AI PM career (not read: fetch limit)
- [AI foundations for PMs](https://www.news.aakashg.com/p/ai-foundations-for-pms) — Primer on how LLMs work for product managers (not read: fetch limit)
- [Steal 6 of my Claude skills](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Post on reusable Claude setups (not read: fetch limit)
- [ChatGPT Codex guide](https://www.news.aakashg.com/p/chatgpt-codex-guide) — Guide to OpenAI's custom GPTs and Codex (not read: fetch limit)
- [AI product strategy](https://www.news.aakashg.com/p/ai-product-strategy) — How to set strategy for AI products (not read: fetch limit)
- [AI customer intelligence](https://www.news.aakashg.com/p/ai-customer-intelligence) — Using AI to synthesise interviews, surveys and tickets (not read: fetch limit)
- [Prompt engineering](https://www.news.aakashg.com/p/prompt-engineering) — Prompting guide, suggested for drafting Gem instructions (not read: fetch limit)
- [Guide to Claude Cowork](https://www.news.aakashg.com/p/guide-claude-cowork) — Claude Projects and Cowork walkthrough (not read: fetch limit)
- [How to build AI products](https://www.news.aakashg.com/p/how-to-build-ai-products) — Process for shipping AI features (not read: fetch limit)
- [Practical AI agents for PMs](https://www.news.aakashg.com/p/practical-ai-agents-pms) — Building agents as a PM (not read: fetch limit)
- [Context engineering](https://www.news.aakashg.com/p/context-engineering) — Why out-of-the-box LLMs need curated context (not read: fetch limit)
- [AI agents for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — When to use agentic versus deterministic steps (not read: fetch limit)
- [AI success metrics interview](https://www.news.aakashg.com/p/ai-success-metrics-interview) — Answering metrics questions for AI products (not read: fetch limit)
- [AI evals explained simply](https://www.news.aakashg.com/p/ai-evals-explained-simply) — Evals primer with Ankit Shukla (not read: fetch limit)
- [Product metrics interview](https://www.news.aakashg.com/p/product-metrics-interview) — Standard product metrics framework (not read: fetch limit)
- [AI PRD](https://www.news.aakashg.com/p/ai-prd) — Writing PRDs for AI features (not read: fetch limit)
- [Roadmaps: advanced techniques](https://www.news.aakashg.com/p/roadmaps-advanced-techniques) — Types of roadmaps teams use (not read: fetch limit)
- [AI prototyping for PMs](https://www.news.aakashg.com/p/ai-prototyping-for-pms) — Building prototypes yourself with AI tools (not read: fetch limit)
- [AI PM interview](https://www.news.aakashg.com/p/ai-pm-interview) — Preparing for AI PM interviews (not read: fetch limit)
- [Interviews via referral](https://www.news.aakashg.com/p/interviews-referral) — Using your network to land interviews (not read: fetch limit)
- [Referrals to get jobs](https://www.news.aakashg.com/p/referrals-to-get-jobs) — How to ask for referrals (not read: fetch limit)
- [AI PM behavioral interview](https://www.news.aakashg.com/p/ai-pm-behavioral-interview-ultimate) — FAANG behavioural interview guide (not read: fetch limit)
- [Master the product sense interview](https://www.news.aakashg.com/p/master-the-product-sense-interview) — Product sense round guide (not read: fetch limit)
- [Crack the product execution interview](https://www.news.aakashg.com/p/crack-the-product-execution-interview) — Execution round guide (not read: fetch limit)
- [Conquer behavioral interviews](https://www.news.aakashg.com/p/conquer-behavioral-interviews-forever) — Behavioural round guide (not read: fetch limit)
- [Xero JAX](https://www.xero.com/us/ai-in-accounting/jax/) — Xero's AI accounting assistant that Lisa Huang's team builds (not read: fetch limit)

## Packages and tools

- [Gemini Gems](https://gemini.google.com/gems) — Custom Gemini assistants with fixed instructions and knowledge files · area: ai-llm
- [Claude Projects](https://claude.ai/) — Claude workspaces that hold project context across chats · area: ai-llm

## Worth learning next

- Set up a layered eval plan (offline evals, LLM judge, product metrics) for an LLM feature you build.
- Hybrid agent design: which steps in a fintech workflow should stay deterministic code.

## Source

- Issue on the web: https://www.news.aakashg.com/p/lisa-huang-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cbff42db3f10ca)
