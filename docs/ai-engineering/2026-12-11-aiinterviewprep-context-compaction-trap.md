---
title: "AI Agent Engineering Interview #68 - The Context Compaction Trap"
source: "AI Interview Prep"
date: 2026-12-11
topic: ai-engineering
tags: [agents, context-engineering, tool-design, token-cost]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-68"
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

## Worth learning next
- Designing token-efficient tools for coding agents (grep/ranged-read patterns)
- Measuring per-turn context composition in agent traces
