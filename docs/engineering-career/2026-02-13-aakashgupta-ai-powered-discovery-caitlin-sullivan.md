---
title: "How to Do AI-Powered Discovery (Step-by-Step with Live Demo) | Caitlin Sullivan"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-13
topic: engineering-career
tags: [product-management, ai-pm, prompt-engineering, claude-code, ai-workflows]
link: "https://www.news.aakashg.com/p/caitlin-sullivan-podcast"
gmail_thread: "19c545c8ea156c11"
---

## Summary

A podcast episode and written guide with user-research specialist Caitlin Sullivan on using LLMs for product discovery. The argument is economic: manual analysis of ten interviews takes 10+ hours, so it rarely happens, while a structured prompt over a transcript takes a few minutes. The guide gives step-by-step workflows for survey analysis (Claude Projects, a structured prompt that demands quotes as evidence, follow-up prompts per segment, export to markdown) and interview analysis (a "value anchors" framework applied the same way to every transcript, then a synthesis ranked by how many users mentioned each theme). It then shows how to turn the workflow into a small Claude Code agent: an instructions file, a script that reads survey data and a transcripts folder, calls the Claude API and writes one markdown report per input.

## Key takeaways

- Structure the prompt like an API contract: give context (product, topic, decision), the exact output sections, a requirement for supporting quotes with timestamps, and a forced "implications for decisions" field; generic "analyze this" prompts give generic output.
- Apply one fixed framework to every interview (retention segment, value anchors with quotes, competitive context, churn risk), then synthesise across interviews ordered by frequency, so one-off comments are separated from patterns (for example 5 of 5 users vs 2 of 5).
- Never accept the first output: iterate with segment-specific follow-ups and export the result to a markdown file, because insights left in chat history are lost.
- Automate only after the manual workflow is stable (about 10 interviews done the same way); then encode it as an instructions file plus scripts and check the agent's output against your manual analysis before trusting it.
- Combine sources: surveys say what users say, interviews what they mean, usage data what they do; qualitative hypotheses ("morning-routine users retain better") can be checked against transcripts the way analytics checks quantitative ones.
- Advanced prompts worth reusing: competitive feature matrix from "considered alternatives" answers, month-over-month theme drift, sentiment and confidence per interview, a 0-10 churn-risk score and a P0/P1/P2 feature matrix.

## Links

- [Episode on the web](https://www.news.aakashg.com/p/caitlin-sullivan-podcast) — The full post with the 73-minute episode and the written guide this note summarises. (not read: fetch limit)
- [Advanced techniques for continuous discovery](https://www.news.aakashg.com/p/advanced-techniques-continuous-discovery) — Earlier guide on running discovery as a weekly habit rather than a project phase. (not read: fetch limit)
- [Customer interviews: advanced techniques](https://www.news.aakashg.com/p/customer-interviews-advanced-techniques) — Earlier guide on asking better interview questions and avoiding leading ones. (not read: fetch limit)
- [The Complete Course on AI Product Management](https://www.news.aakashg.com/p/complete-course-ai-product-management) — The newsletter's long-form course on AI product management, listed under related content. (not read: fetch limit)
- How to Do Product Discovery Right — Earlier newsletter post on the discovery process, linked from the "combine all three sources" advice. (not read: link not resolved)
- Teresa Torres' Guide to AI Discovery — Related podcast episode on continuous discovery with AI tools. (not read: link not resolved)
- Complete Course: AI Product Discovery — Related podcast episode, a full course on AI-assisted discovery. (not read: link not resolved)
- Ultimate Guide to Knowing Your Users as a PM — Related podcast episode on user understanding. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used here to write the survey and interview analysis scripts. · area: ai-llm
- [Claude Projects](https://www.anthropic.com/news/projects) — Claude workspaces with uploaded files that persist across conversations, used to keep research data and past analyses together. · area: ai-llm
- [Otter.ai](https://otter.ai) — Automatic meeting transcription, suggested for interview transcripts. · area: utilities
- [Descript](https://www.descript.com) — Audio and video editor that produces transcripts from uploaded recordings. · area: utilities
- [Riverside](https://riverside.fm) — Remote recording studio that records and transcribes interviews. · area: utilities

## Worth learning next

- Batch LLM processing from Node.js: loop over files, call the API with a fixed prompt, validate structured output and write reports (the same pattern as this agent).
- Structured outputs and evals: how to check that an automated analysis matches a human baseline before you schedule it.
- Product discovery basics if you're moving toward a lead or PM-adjacent role: continuous discovery and interview technique.

## Source

- Issue on the web: https://www.news.aakashg.com/p/caitlin-sullivan-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c545c8ea156c11)
