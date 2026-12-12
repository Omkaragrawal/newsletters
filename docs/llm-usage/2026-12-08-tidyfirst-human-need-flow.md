---
title: "Human Need: Flow"
source: "Software Design: Tidy First?"
date: 2026-12-08
topic: llm-usage
tags: [coding-agents, developer-productivity, flow, agent-metrics]
link: "https://newsletter.kentbeck.com/p/human-need-flow"
gmail_thread: "1a255f8b547e1b27"
---

## Summary

Kent Beck argues that agentic coding is drifting toward long, autonomous turns that destroy developer flow, and asks what an agent ("the genie") would look like if it respected human attention. He proposes a few metrics to track as a consequence of better design rather than as targets, and suggests simple experiments such as capping turn length. A coda introduces "generate then validate": let ideas form fully before evaluating them.

## Key takeaways

- Attention comes in quanta: 0.1 s feels instant, 1 s keeps you on task, 10 s loses your train of thought, 1 min and you drift away.
- Metrics worth baselining: turn length (prompt to work to waiting on a human), time spent waiting for human decisions, the variance of turn length (not just the average), and question quality.
- Shorter turns must not come from dumber questions; track what share of the agent's questions you were glad it asked.
- Cheap experiment: instruct the agent "never take a turn longer than X; if you exceed X, stop, discard partial work and ask for help."
- "Can't Because" reframing: turn "won't work because X" into "when not X, it will work" to convert objections into goals.

## Links

- [Human Need: Flow](https://newsletter.kentbeck.com/p/human-need-flow) — Apart from links to two of the author's own earlier posts and a sponsor slot, the post has no outbound content links. It argues coding agents should be designed around human attention spans, proposes turn length, waiting time, turn-length variance and question quality as metrics, and ends with a short note on separating idea generation from evaluation.

## Worth learning next

- Breaking tasks into small, verifiable steps for Claude Code or Codex sessions to keep turns short.
- Instrumenting your own agent usage (turn duration, interruptions) to see where flow is lost.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/human-need-flow
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a255f8b547e1b27)
