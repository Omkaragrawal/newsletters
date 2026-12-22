---
title: "AI Agent Engineering Interview #21 - The Unified Diff Trap"
source: "AI Interview Prep"
date: 2026-10-10
topic: ai-engineering
tags: [coding-agents, tool-design, agent-harness, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-21"
gmail_thread: "1a1261acb636323a"
---

## Summary

An interview scenario: a coding agent with only a bash tool keeps botching file edits. The answer is to fix the agent-computer interface rather than the model: keep bash for exploring and running tests, and add a dedicated content-anchored search/replace edit tool that rejects ambiguous matches, in the edit format the model was trained on.

## Key takeaways

- Bash gives capability, not reliability. Failure modes: a decision tax on every edit (sed vs a Python one-off vs patch), escaping hell where a miscounted backslash makes sed silently match nothing or corrupt the file, and line-number drift that breaks unified diffs as earlier edits shift lines.
- Give edits their own tool: file path + exact old text + new text, plus a write-file tool for new files. It anchors on content, needs no shell escaping, and returns actionable errors ("0 matches", "3 matches").
- Reject non-unique matches; the agent then adds surrounding lines until the match is unique, a few tokens for a big reliability gain.
- The best edit format is the one the model was trained on; models drop sharply in harnesses with unfamiliar formats, which is why labs train across several harnesses.

## Links

- [AI Agent Engineering Interview #21](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-21) — The post itself; it has no outbound links.

## Worth learning next

- Designing tool schemas and error messages for LLM agents (MCP tools in a Node.js server).
- How Claude Code and similar harnesses structure their edit tools.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-21
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1261acb636323a)
