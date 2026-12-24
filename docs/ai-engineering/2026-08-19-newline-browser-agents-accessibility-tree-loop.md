---
title: "Members-only browser agents session, open for 24 hours"
source: "newline (fullstack.io)"
date: 2026-08-19
topic: ai-engineering
tags: [ai-agents, browser-agents, accessibility, prompt-injection, agent-harness]
link: ""
gmail_thread: "1a016866587d9e21"
---

## Summary

A newline mail (promoting a recording of its paid AI Lab session) that explains how browser agents actually work. It notes that OpenAI's Atlas browser was shut down while its features moved into the ChatGPT app, Codex and a Chrome extension, and that agent scores on the Online-Mind2Web benchmark climbed from about 30% in late 2024 to above 90% this year. The point: the browser product matters less than the harness that sits between the model and Chrome. It walks through a minimal agent loop built on the accessibility tree and shows a prompt-injection attack that only a domain allow-list stopped.

## Key takeaways

- A browser agent is three parts: the model picks the next action, your harness turns it into Chrome DevTools Protocol calls, and Chrome executes it. The model never touches the browser, so the harness's real job is choosing what the model gets to read.
- Feed the accessibility tree, not screenshots: each element comes as role, name and a numeric id the model can point at, so it avoids pixel-guessing (such as 24px date-picker cells). Filtering the tree to clickable or typeable elements cut several hundred lines of HTML to about 15.
- The loop: read the filtered tree, send it with the task, get back one JSON action (for example `{"action":"type","id":310,"text":"..."}`), execute, screenshot, re-read, repeat until the model says done. It took 6 Chrome calls and about 40 lines of Python.
- The filter is generic: it keeps kinds of elements and never names specific ones, so the model finds the Submit button by itself.
- Hidden text written to look like normal page content sent 3 of 6 current models to an attacker URL in 9 of 9 runs. A 10-line allow-list of domains blocked it at the first step every time; prompt tweaks don't fix this.
- Benchmark runs were scored by different judges, so read the trend, not the ranking.

## Packages and tools

- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) — The protocol DevTools uses to drive Chrome; the harness sends the agent's actions over it. · area: devops-infra
- [Online-Mind2Web](https://github.com/OSU-NLP-Group/Online-Mind2Web) — Benchmark of 300 real tasks on 136 live websites for web agents. · area: ai-llm
- [ChatGPT Atlas](https://openai.com/index/introducing-chatgpt-atlas/) — OpenAI's AI browser, shut down on August 9; agent mode moved to the ChatGPT desktop app and Codex. · area: ai-llm

## Worth learning next

- Build the 40-line loop yourself with Playwright or raw CDP in Node.js, using `Accessibility.getFullAXTree`, to see how much context filtering matters.
- Agent egress controls: domain allow-lists and tool-call policies as the defence against indirect prompt injection.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a016866587d9e21)
