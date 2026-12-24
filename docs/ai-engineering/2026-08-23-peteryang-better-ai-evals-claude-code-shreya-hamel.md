---
title: "How to Build Better AI Evals with Claude Code in 5 Steps | Shreya & Hamel"
source: "Behind the Craft (Peter Yang)"
date: 2026-08-23
topic: ai-engineering
tags: [evals, error-analysis, agent-skills, claude-code, llm-as-judge, podcast]
link: "https://creatoreconomy.so/p/how-to-build-better-ai-evals-with-claude-code-shreya-hamel"
gmail_thread: "1a02ef565910c6ec"
---

## Summary

Peter Yang has eval experts Shreya Shankar and Hamel Husain audit the evals he wrote for his own AI skill (a podcast-production skill), live on the show. They find his rule-based "top-down" evals solid but his data-driven "bottom-up" evals almost missing, then demo their free Error Discovery skill for Claude Code and Codex, which turns real outputs and human edits into evals. The episode covers grading each criterion with its own agent, reviewing output labels to find failures, making failures into reusable evals, and where human judgement is still needed. The email cuts off before the five-step walkthrough.

## Key takeaways

- Two kinds of eval: top-down checks are rules you write before seeing data (for example "every takeaway is 240 to 330 characters"); bottom-up checks come from comparing the AI's output with your final human edits. Most teams only have the first kind, and models are bad at producing the second on their own.
- Before turning a failure into an eval, run the system on 10 to 20 past examples and compare against what you actually shipped, so one odd case doesn't produce an overfit eval.
- Give each eval criterion its own grader agent rather than one judge scoring everything at once.
- Error analysis comes first: read and label real outputs to find failure modes, then write evals for the failures that recur; human judgement stays essential for deciding what counts as a failure.

## Links

- [How to Build Better AI Evals with Claude Code in 5 Steps](https://creatoreconomy.so/p/how-to-build-better-ai-evals-with-claude-code-shreya-hamel) — The full post with the episode, timestamps and the five-step walkthrough of the skill. (not read: fetch limit)
- [Evals Skills for Coding Agents](https://hamel.dev/blog/posts/evals-skills/) — Hamel's post introducing the eval skills that Claude Code and Codex can run against your own data. (not read: fetch limit)
- [Automating Error Analysis](https://hamel.dev/notes/llm/ai-product-engineering/evals-error-analysis.html) — Hamel's notes on using an agent to speed up reviewing outputs and grouping failure modes. (not read: fetch limit)

## Packages and tools

- [evals-skills](https://github.com/hamelsmu/evals-skills) — Hamel Husain and Shreya Shankar's free skills, including Error Discovery, for building evals from real outputs in Claude Code or Codex · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used to run the eval skill · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, also supported by the skill · area: ai-llm

## Worth learning next

- Error analysis on an LLM feature: sample real outputs, label failures, then write evals only for recurring ones.
- Per-criterion LLM-as-judge graders and how to check them against human labels.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-to-build-better-ai-evals-with-claude-code-shreya-hamel
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a02ef565910c6ec)
