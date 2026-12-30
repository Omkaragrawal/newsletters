---
title: "2026's OCR engines, put to the test"
source: "Towards Data Science"
date: 2026-12-29
topic: ai-engineering
tags: [ocr, prompt-injection, claude-code, claude-skills, digest]
link: ""
gmail_thread: "1a2bee22a540c43f"
---

## Summary

TDS Daily for Monday 28 December: six new articles, led by a year-long evaluation of 39 OCR engines across six tasks, plus pieces on a reusable Claude skill for dashboard style, prompt-injection detectors tested on a support inbox, the design of a Claude Code agent that edits YouTube Shorts, seed variance in robot RL training and Prolog-backed symbolic reasoning with LLMs. Last week's reader favourites and a vibe-coding roadmap follow; the Baseshift sponsor slot and sister-newsletter promos are left out.

## Key takeaways

- Prompt-injection detectors need testing on your own traffic: the issue's teaser is that polite, ordinary-sounding injections are the ones that get through, so benchmark detectors on realistic mail rather than obvious attack strings.
- OCR engine choice is task-specific: one author compared 39 engines on six distinct OCR tasks over 2026, a reminder to evaluate on your document types rather than trust a single leaderboard.
- Encode recurring preferences (such as a dashboard style) as one reusable Claude skill instead of repeating them in prompts.
- A single training run can mislead: with five seeds, mixed floor surfaces won by 30% in a MuJoCo robot experiment that one seed would not have shown reliably.
- Making LLM answers checkable by translating them into Prolog is one route to verifiable reasoning.

## Links

### Today's latest

- [I Spent 2026 Evaluating 39 Engines for 6 OCR Tasks](https://towardsdatascience.com/i-spent-2026-evaluating-39-ocr-engines-on-6-tasks/) — Ida Silfverskiold's comparison of 39 OCR engines across six task types. (not read: from issue text)
- [Teaching Claude My Dashboard Style With One Reusable Skill](https://towardsdatascience.com/teaching-claude-my-dashboard-style-with-one-reusable-skill/) — Robin Von Malottki packages a personal dashboard style into a single Claude skill. (not read: from issue text)
- [Prompt Injection Detectors in Practice: Testing Three Models on a Support Inbox](https://towardsdatascience.com/prompt-injection-detectors-in-practice-testing-three-models-on-a-support-inbox/) — Sarah Schürch tests three injection-detection models on support mail; the issue's subtitle says polite injections win. (not read: from issue text)
- [4 Design Choices Behind Our Claude Code Agent That Edits YouTube Shorts](https://towardsdatascience.com/4-design-choices-behind-our-claude-code-agent-that-edits-youtube-shorts/) — Tomaz Bratanic on four design decisions in a Claude Code-based video editing agent. (not read: from issue text)
- [I Trained My MuJoCo Robot Once. Five Seeds Showed Mixed Floors Won by 30%.](https://towardsdatascience.com/i-trained-my-mujoco-robot-once-five-seeds-showed-mixed-floors-won-by-30/) — Abdul Muhammad on seed variance in robot RL training. (not read: from issue text)
- [Fully Symbolic Reasoning with LLMs (OpenAristotle)](https://towardsdatascience.com/how-prolog-makes-llm-answers-checkable-openaristotle/) — Sergiu Nistor's project using Prolog to make LLM answers checkable. (not read: from issue text)
- [Introducing ShipAI](https://towardsdatascience.com/introducing-shipai/) — TDS's new video showcase for real-world AI work. (not read: from issue text)

### Reader favourites

- [Turn the SDLC Into a Loop for Agents That Build and Become Software](https://towardsdatascience.com/turn-the-sdlc-into-a-loop-for-agents-that-build-and-become-software/) — Barr Moses on reshaping the software lifecycle into a loop for agents. (not read: from issue text)
- [5 Spark 4.3 Features You Can Use Now, From ASOF JOIN to ZIP Reads](https://towardsdatascience.com/5-spark-43-features-you-can-use-now-from-asof-join-to-zip-reads/) — Thomas Reid on five new Spark 4.3 features. (not read: from issue text)

### Learning corner

- [Vibe Coding Roadmap](https://roadmap.sh/vibe-coding) — roadmap.sh path for shipping an AI-built app with guardrails for production. (not read: from issue text)

## Packages and tools

- [MuJoCo](https://mujoco.org/) — Physics simulator used for the robot RL seed experiment. · area: ai-llm
- [Apache Spark](https://spark.apache.org/) — Distributed data engine; 4.3 adds ASOF JOIN and ZIP reads among other features. · area: databases-orms
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, base of the YouTube Shorts editing agent. · area: ai-llm

## Worth learning next

- Add a prompt-injection detector in front of an agent that reads customer email or webhooks, and test it with polite, plausible injections.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bee22a540c43f)
