---
title: "I don't read every GitHub issue anymore"
source: "newline"
date: 2026-06-02
topic: llm-usage
tags: [bug-triage, mcp, claude-code, github, agent-permissions]
link: ""
gmail_thread: "19e8547b91a21531"
---

## Summary

A short practical note on letting Claude Code do a first pass over a GitHub issue tracker every morning through the GitHub MCP server. The agent labels each new issue, drafts replies where the answer is obvious and leaves a short list that needs a human. The mail gives the full triage prompt, explains why permissions stay narrow, and says the first week of mislabels is where the real work happens. It closes with a promo for a paid in-person workshop, which is not covered here.

## Key takeaways

- Grant only safe verbs to a triage agent (read an issue, add a label, write a comment) and withhold closing issues or pushing code; post replies as editable drafts.
- Write the triage prompt as explicit buckets: needs-info with a polite ask, duplicate with a link to the original, good-first-fix with where to look, and needs-triage left alone with no comment; end with a short summary of the needs-triage list.
- Expect mislabels in week one and turn each miss into a rule in the prompt, for example anything mentioning data loss is always needs-triage.
- MCP's value is letting the model act on the tracker instead of describing how you would; that is also why the label scheme must be easy to spot-check and roll back.
- What the agent can't learn from a prompt is which "small" bugs are load-bearing and which reporters are usually right; that needs tuning against the real tracker over weeks.

## Packages and tools

- [GitHub MCP Server](https://github.com/github/github-mcp-server) — Official MCP server that lets an agent read issues, add labels and comment · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Runs the scheduled 6 AM triage prompt · area: ai-llm

## Worth learning next

- Scoping MCP tool permissions for unattended agents
- Running scheduled agent jobs against a repo with rollback-friendly side effects

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8547b91a21531)
