---
title: "AI Agent Engineering Interview #15 - The Pixel-Memory Paradox"
source: "AI Interview Prep"
date: 2026-10-04
topic: ai-engineering
tags: [computer-use-agents, context-engineering, agent-memory, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-15"
gmail_thread: "1a1066f7e4baecac"
---

## Summary

An interview question: a computer-use agent that appends every screenshot and action to its context works on 15-step tasks but starts repeating actions around step 80 of a 300-step workflow, and the team wants a 2M-token model. The post explains why a bigger window will not help and what the agent should carry forward instead.

## Key takeaways

- This is a memory design problem, not a capacity problem: the window is not full, it is noisy.
- Cost grows quadratically because each call resends the whole history: at about 1,500 tokens per screenshot, the last call alone carries about 450K tokens and the whole run tens of millions. Prompt caching cuts the bill but not the attention problem.
- Context rot: with 80 near-identical frames the model loses track of which is "now", trusts an old frame and repeats an action. Advertised context is not effective context.
- Carry forward only the current screenshot plus the last 2 or 3, the full action history as text (about 20 tokens per click), and a structured progress ledger of subgoals done, subgoals pending and facts extracted.
- Every N steps compact older history into the ledger and drop raw frames; add a loop guard that forces a replan when the same action hits the same screen state twice.

## Worth learning next

- Progress ledgers and compaction for long-running coding agents

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-15
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1066f7e4baecac)
