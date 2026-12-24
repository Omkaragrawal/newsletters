---
title: "Advisor Strategy in Agents"
source: "Daily Dose of Data Science"
date: 2026-04-10
topic: ai-engineering
tags: [model-routing, agent-costs, claude-api, fine-tuning, unsloth]
link: "https://blog.dailydoseofds.com/p/advisor-strategy-in-agents"
gmail_thread: "19d78e2100a9f247"
---

## Summary

The issue explains the "advisor" pattern for cutting agent token costs: a cheaper executor model does the work and only consults a stronger model at hard decision points. It compares Anthropic's new advisor tool in the Claude API (Sonnet or Haiku as executor, Opus as an on-demand advisor) with a UC Berkeley paper that trains a small 7B model with reinforcement learning to write per-instance advice for a frozen black-box model. Both show large gains on benchmarks at lower cost than running the frontier model throughout. A short opener points to Unsloth Studio, a local no-code GUI for fine-tuning models such as Gemma 4. The usual list of the newsletter's own crash courses at the end is left out.

## Key takeaways

- You rarely need the strongest model on every token: an executor model that calls a frontier "advisor" only when stuck gets close to frontier quality at a fraction of the cost.
- Anthropic's advisor tool numbers as reported: Sonnet with an Opus advisor gained 2.7 points on SWE-bench Multilingual while costing 11.9% less per task than Sonnet alone; Haiku with Opus scored 41.2% on BrowseComp versus 19.7% for Haiku alone.
- It's a one-line tool definition (`type: advisor_20260301`, advisor `model`, `max_uses`); advisor tokens bill at the advisor's rate, but each call typically produces only about 400-700 tokens.
- The Berkeley "Advisor Models" approach trains Qwen2.5 7B with GRPO to inject advice into a black-box model's prompt: GPT-5 rose from 31.2% to 53.6% on a tax-filing benchmark, and a trained advisor cut Gemini 3 Pro's SWE-agent steps from 31.7 to 26.3 at the same resolve rate.
- The black-box model never changes in the Berkeley setup, so the pattern works even for closed APIs you can't fine-tune.

## Links

- [Unsloth Studio / Gemma 4 fine-tuning notebook](https://unsloth.ai/) — Unsloth's free Colab notebook and local browser GUI for fine-tuning Gemma 4 without code: pick a model and dataset and start training. (not read: link not resolved)
- [Advisor tool (Claude API docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) — Anthropic's documentation for letting an executor model consult a stronger advisor model mid-task. (not read: fetch limit)
- [How to Train Your Advisor: Steering Black-Box LLMs with Advisor Models](https://arxiv.org/abs/2510.02453) — The UC Berkeley paper that trains a small model with RL to generate per-instance advice for a frozen black-box LLM. (not read: fetch limit)

## Packages and tools

- [Unsloth](https://github.com/unslothai/unsloth) — Fast, memory-efficient LLM fine-tuning library; Unsloth Studio adds a local no-code GUI. · area: ai-llm
- [Claude API advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) — Server tool that lets Sonnet or Haiku consult Opus during a task. · area: ai-llm

## Worth learning next

- Try the advisor tool on an existing agent loop and log how often the advisor is called and the cost per task before and after.
- Compare the advisor pattern with plain model routing (classify the request first, then pick a model) for a Node.js backend that calls LLMs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/advisor-strategy-in-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d78e2100a9f247)
