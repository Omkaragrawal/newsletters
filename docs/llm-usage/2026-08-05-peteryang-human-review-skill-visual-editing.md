---
title: "Use My /Human-Review Skill to Edit HTML and Markdown Files Visually"
source: "Peter Yang (Creator Economy)"
date: 2026-08-05
topic: llm-usage
tags: [agent-skills, claude-code, human-in-the-loop, ai-slop, markdown]
link: "https://creatoreconomy.so/p/use-my-human-review-skill-to-edit-html-markdown-visually"
gmail_thread: "19fd242b9d5971bc"
---

## Summary

Peter Yang releases /human-review, a free skill for Claude Code, Codex and similar agents that opens an HTML or Markdown file (or a localhost page) in a local visual editor. You edit text in place, resize images, and leave Google-Docs-style comments on a selection, then send all edits and comments to the agent in one batch. Under the hood a small local server records each change per page and the agent waits for feedback in ten-minute windows, so nothing leaves the machine and no account or API key is needed. The post argues this keeps a human review step in the loop so agent-made documents and UI copy don't drift into "AI slop".

## Key takeaways

- Giving feedback on agent-made files in chat is lossy; anchoring edits and comments to the exact element and sending them as one batch gives the agent precise, reviewable instructions.
- The design is a local feedback loop: a tiny server stores edits, deletions and comments grouped by page, and the agent long-polls (10-minute windows) until you press Send.
- HTML edits and resizes are written straight to the file; Markdown and localhost pages need Send so the agent applies them to the source, a useful distinction when the rendered view isn't the source of truth.
- Install by asking the agent to install the GitHub repo globally, then run `/human-review <file>` or `/human-review <localhost URL>`; useful for planning docs, landing pages and product copy.

## Links

- [human-review on GitHub](https://github.com/petergyang/human-review) — The skill's repository with install steps for Claude Code, Codex and other agents. (not read: fetch limit)
- [no-ai-slop on GitHub](https://github.com/petergyang/no-ai-slop) — The author's earlier open-source skill for removing AI-sounding writing, which he says passed 4K stars. (not read: fetch limit)
- [Lavish](https://github.com/kunchenguid/lavish-axi) — Kun Chen's agent review tool that inspired /human-review, which adds direct editing and Markdown support on top of the idea. (not read: fetch limit)

## Packages and tools

- [human-review](https://github.com/petergyang/human-review) — Agent skill that opens HTML/Markdown in a local visual editor and sends batched edits and comments back to the agent · area: ai-llm
- [no-ai-slop](https://github.com/petergyang/no-ai-slop) — Agent skill that strips AI-style phrasing from writing · area: ai-llm
- [lavish-axi](https://github.com/kunchenguid/lavish-axi) — Visual review and annotation tool for agent-made artifacts · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent; target of the skill · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent; also supported · area: ai-llm

## Worth learning next

- How agent skills are packaged (SKILL.md plus scripts) and how a skill can run a local helper server the agent talks to.
- Long-polling vs webhooks for human-in-the-loop agent steps, and how to apply the same pattern to code review of agent PRs.

## Source

- Issue on the web: https://creatoreconomy.so/p/use-my-human-review-skill-to-edit-html-markdown-visually
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd242b9d5971bc)
