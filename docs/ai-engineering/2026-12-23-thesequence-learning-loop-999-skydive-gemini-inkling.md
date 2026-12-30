---
title: "The Sequence Learning Loop - Issue #999: Inside Skydive, Gemini and Inkling Interaction, Where the World Can Change Mid-Answer"
source: "TheSequence"
date: 2026-12-23
topic: ai-engineering
tags: [ai-news, multimodal, computer-use-agents, tool-calling, agents]
link: "https://thesequence.substack.com/p/the-sequence-learning-loop-issue-1b7"
gmail_thread: "1a2a2cc4c711b082"
---

## Summary

A follow-up analysis of last week's AI releases, framed around one question: when new information arrives while a model is still answering, how much of its work is still useful? It covers Google's Gemini Live Duplex (updating answers mid-sentence while watching live video, tested with a kitchen video where oats go into a pan during the answer), OpenAI's Skydive for desktop agents, Thinking Machines' Inkling Interaction, and Gemini Decision 2, Helium and Titanium. Only the introduction and TLDR are free; the per-model analysis is for paid subscribers.

## Key takeaways

- Streaming beats polling for computer-use agents: OpenAI's Skydive streams screen frames instead of requesting screenshots and cut desktop task time on OSWorld 2.1 from about eleven minutes to two.
- Real-time multimodal assistants need to revise an answer already in progress when the scene changes; LiveAV-Bench measures this "visual steering" gap, and it remains hard for current models.
- Full-duplex agents can call tools without pausing the conversation: Inkling Interaction forks a parallel token branch for the tool call while the main reply continues.
- Other releases in the batch: Gemini Decision 2 (single-pass multimodal checks), Gemini Helium (25 agents playtesting), Gemini Titanium (hunting vulnerabilities in Chromium).

## Links

- [Inside Skydive, Gemini and Inkling Interaction](https://thesequence.substack.com/p/the-sequence-learning-loop-issue-1b7) — The post itself; the introduction sets up the mid-answer-change problem and the analysis of each release is behind the paywall. (partly read: paywall)
- DeepMind test video — The kitchen video used as the author's favourite benchmark of the week, where the scene changes while the assistant is answering. (not read: from issue text; redirect-only link)

## Worth learning next

- Streaming vs request/response designs for agent observation loops, and what that means for latency budgets in tool-calling backends.
- Running tool calls concurrently with generation (speculative or parallel branches) and how to cancel stale work when new input arrives.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-learning-loop-issue-1b7
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a2cc4c711b082)
