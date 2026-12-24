---
title: "worst context bug ever?"
source: "Staying Ahead"
date: 2026-06-05
topic: llm-usage
tags: [context-engineering, claude-code, agents, claude-md, rag]
link: "https://newsletter.stayingahead.com/p/guide-improve-ai-output"
gmail_thread: "19e97bbe41f02c4f"
---

## Summary

Vaibhav Sisinty argues that most inconsistent agent output is a context problem, not a prompting problem, and shows it by building the same research agent twice: once in Python on the Claude API with Tavily for web retrieval, and once as a Claude Code workflow driven by config files. The API version adds retrieval so answers are grounded and citable, then keeps multi-turn sessions healthy by compacting old turns into a summary. The Claude Code version moves the same decisions into `CLAUDE.md`, path-scoped rules and a skill, so the context architecture loads on every session. The code itself is in screenshots and a linked Google Doc.

## Key takeaways

- Before rewriting a prompt for the tenth time, check what the model can actually see: an agent given a task without the information it needs will be capped at its training data and produce unverifiable citations.
- Context engineering is four decisions: what enters the window, when, in what order, and how much fits before quality drops; the author frames the levers as retrieval, truncation, isolation and offloading.
- For multi-turn research, compact resolved turns into a running summary, but cheap-model summaries (Haiku) can silently drop an early constraint the rest of the session depends on; compact with a stronger model (Sonnet) for nuanced technical work.
- In Claude Code, put durable conventions in `CLAUDE.md` and keep it updated when decisions change (a stale one caused most of the author's bugs); use `.claude/rules/*.md` that load only for matching file patterns, and a `.claude/skills/<name>/SKILL.md` for the repeatable workflow.
- Extensions that pay off: a cheap planning pass that splits the topic into 3-5 sub-questions with separate retrieval, a yes/no relevance filter per source before synthesis, and a `research-index.json` referenced from `CLAUDE.md` so past research is reusable.

## Links

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic's engineering guide that the issue's diagrams link to, on curating the smallest high-signal set of tokens for an agent across prompts, tools, retrieval and long-horizon techniques like compaction and note-taking. (not read: fetch limit)
- The full code for both versions is in a shared Google Doc linked from the issue's screenshots. (not read: failed)

## Packages and tools

- [anthropic](https://pypi.org/project/anthropic/) — Anthropic's Python SDK, used for the API version of the agent. · area: ai-llm
- [tavily-python](https://pypi.org/project/tavily-python/) — Python client for Tavily web search, used for retrieval. · area: ai-llm
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's coding agent; the second build uses its CLAUDE.md, rules and skills. · area: ai-llm

## Worth learning next

- Claude Code path-scoped rules and skills, to encode project conventions once instead of repeating them per session.
- Compaction strategies (running summaries, note files, sub-agent isolation) and how to test that a summary kept the constraints that matter.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/guide-improve-ai-output
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e97bbe41f02c4f)
