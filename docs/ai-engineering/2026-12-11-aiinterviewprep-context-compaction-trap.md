---
title: "AI Agent Engineering Interview #68 - The Context Compaction Trap"
source: "AI Interview Prep"
date: 2026-12-11
topic: ai-engineering
tags: [agents, context-engineering, tool-design, token-cost]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-68"
gmail_thread: "1a2650373d23656a"
---

## Summary
An interview question built on a profiling result: in agent traces, tool observations take about 84% of the context, while actions and reasoning are under 20% combined. In coding agents, repo reading alone is about 76%. Tuning the compaction prompt therefore optimizes the wrong stage. The better fix is filtering at ingestion time, so that read tools return only what the agent needs instead of dumping whole files that get re-sent every turn and summarized later.

## Key takeaways
- Profile where context tokens come from before tuning summarization or buying a bigger context window.
- A naive read(file) costs three times: it inlines the whole file, re-sends it each turn, and then pays again when compaction risks dropping the one important line.
- Intent-conditioned reads: the agent states why it's reading, and a small cheap model extracts the relevant spans.
- Search, then fetch only a line range (get(path, start, n)), instead of reading whole files.
- Write oversized output to disk and return a preview plus a pointer, so the full source stays one tool call away.
- Always return metadata (total lines, lines returned, truncated flag) so the agent knows what it didn't see and doesn't draw confident wrong conclusions.

## Links

### Related papers (from the author's comment on the post)

- [The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management](https://arxiv.org/abs/2508.21433) — Compares plain observation masking with LLM summarisation for software-engineering agents whose context keeps growing, and adds a hybrid of the two. Masking roughly halves cost against an unmanaged agent while solving about as many tasks as summarisation, and the hybrid cuts cost further.
- [SWE-Pruner: Self-Adaptive Context Pruning for Coding Agents](https://arxiv.org/abs/2601.16746) — A small 0.6B model prunes code context down to the lines relevant to a goal the coding agent states for its current step. It cut tokens by 23 to 54% on SWE-Bench Verified with equal or better success, and compressed up to 14.84x on LongCodeQA with little loss.
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Introduces SWE-agent and its purpose-built interface for viewing files, editing and running tests, which set state-of-the-art results on SWE-bench and HumanEvalFix. It argues that the design of the interface, including what it shows the model, shapes agent behaviour and results.
- [Solving Context Window Overflow in AI Agents](https://arxiv.org/abs/2511.22729) — Lets agents handle tool outputs of any size by giving the model memory pointers to the data instead of the raw output, avoiding the losses of truncation and summarisation. In a materials-science workflow that normal pipelines could not finish, it succeeded with about one-seventh of the tokens.

## Packages and tools

- [OpenClaw](https://www.npmjs.com/package/openclaw) — Open-source personal AI agent; its memory_search and memory_get tools are the article's example of retrieving only the snippets an agent needs instead of loading whole files · area: ai-llm
- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — Coding agent from the cited paper, built around a purpose-built interface for viewing and editing files · area: ai-llm

## Worth learning next
- Designing token-efficient tools for coding agents (grep/ranged-read patterns)
- Measuring per-turn context composition in agent traces

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-68
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2650373d23656a)
