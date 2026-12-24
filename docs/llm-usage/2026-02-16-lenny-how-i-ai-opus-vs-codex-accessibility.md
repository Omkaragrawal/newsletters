---
title: "This week on How I AI: Opus vs. Codex showdown, and AI for accessibility"
source: "Lenny's Newsletter (How I AI)"
date: 2026-02-16
topic: llm-usage
tags: [coding-agents, claude-code, codex, code-review, accessibility]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-opus-vs-codex"
gmail_thread: "19c6736156698395"
---

## Summary

The weekly How I AI roundup covers two episodes. In the first, Claire Vo pits Claude Opus 4.6 against GPT-5.3 Codex on real work (a marketing site redesign, component refactors, MCP integrations) and ships 44 PRs in five days; her conclusion is to use Opus to build and Codex to review. In the second, Joe McCormick, a principal engineer at Babylist who has lost most of his central vision, live-builds small Claude Code Chrome extensions that describe Slack images, fix typos and summarise links on a keyboard shortcut.

## Key takeaways

- Pair models by strength: let Opus 4.6 build a feature to 80-90%, have GPT-5.3 Codex review it for edge cases and architecture problems, then send the fixes back to Opus. It mirrors a junior builds, senior reviews loop.
- Codex follows instructions literally and overfits to the last prompt, which hurts greenfield creative work but makes it a strong reviewer; Opus plans and runs long creative tasks well but its first design pass is generic and needs high-level feedback.
- The harness matters as much as the model: Cursor's plan mode, to-dos and exploration tools got better results from both models than their native apps.
- Opus 4.6 Fast costs about $150 per million output tokens (6x standard Opus); worth it only with a "token abundance" view of ROI against engineering time.
- Accessibility tricks for Claude Code: Ctrl+G to edit the prompt in a text editor, a sound alert when the agent needs input, and numbered option keys (1 yes, 2 variations, 3 no) so a screen reader user can navigate without visual cues.
- Running a web app (Slack) in Chrome rather than its desktop client lets you extend it with your own extensions; turning repeated extension patterns into a Claude Skill makes each new micro tool faster to build.

## Links

- [How I AI: GPT-5.3 Codex vs. Claude Opus 4.6, shipping 44 PRs in 5 days](https://www.chatprd.ai/how-i-ai/gpt-5-3-codex-vs-claude-opus-4-6) — Episode write-up: Opus was stronger at creative visual building, Codex at architecture review, and the build-then-review split produced 44 merged PRs in five days.
- [How to combine Claude Opus and GPT-5.3 Codex for high-velocity code refactoring](https://www.chatprd.ai/how-i-ai/workflows/how-to-combine-claude-opus-and-gpt-5-3-codex-for-high-velocity-code-refactoring) — Step-by-step workflow: Opus drafts the refactor, Codex reviews for architecture, performance and edge cases, you pick the fixes that matter, run repo checks and ship after normal PR review.
- [How to redesign a marketing website using Claude Opus 4.6](https://www.chatprd.ai/how-i-ai/workflows/how-to-redesign-a-marketing-website-using-claude-opus-4-6-for-creative-development) — Start from the real codebase and a broad brief in Cursor, reject the generic first pass, give high-level creative direction to build a visual system, then apply it site-wide and check desktop and mobile widths.
- [How I AI: building custom AI accessibility tools for Slack with Claude Code](https://www.chatprd.ai/how-i-ai/custom-ai-accessibility-tools-for-slack-claude-code) — Joe McCormick's narrow Chrome extensions (image descriptions, typo fixes, link summaries) and a 25-minute live build using a dictated PRD and screenshots for debugging.
- [Build a Slack link summarizer with Claude Code](https://www.chatprd.ai/how-i-ai/workflows/slack-link-summarizer-using-claude-code) — A local Manifest V3 extension that turns links in the focused Slack message into an accessible modal with three to five takeaways, built with Claude Code and a model API returning structured output.
- [Create a fast, accessible AI spell checker for any website](https://www.chatprd.ai/how-i-ai/workflows/accessible-ai-spell-checker-for-any-website) — A keyboard-shortcut extension that fixes typos in the active text field without rewording, announcing progress through an ARIA live region for screen readers.
- [Build a custom AI tool to describe images in Slack](https://www.chatprd.ai/how-i-ai/workflows/ai-tool-to-describe-images-in-slack) — Ctrl+Shift+D describes the image in the focused Slack message in an accessible modal that accepts follow-up questions, using a vision model API.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used to build the accessibility extensions. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent and app, here running GPT-5.3 Codex as the reviewer; its app puts repos, branches, worktrees, diffs and PRs up front. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor whose plan mode and to-dos worked best as the harness for both models. · area: ai-llm

## Worth learning next

- Set up a two-agent loop on a Node.js repo: one agent implements, a second reviews the diff for edge cases before you open the PR.
- Chrome Manifest V3 extensions with keyboard commands and ARIA live regions, as a pattern for small personal tools.
- Packaging repeated agent instructions as Claude Skills.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-opus-vs-codex
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6736156698395)
