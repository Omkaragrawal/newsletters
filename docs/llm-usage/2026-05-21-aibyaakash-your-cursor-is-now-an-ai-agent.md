---
title: "Your Cursor Is Now an AI Agent"
source: "AI by Aakash"
date: 2026-05-21
topic: llm-usage
tags: [ai-tools, computer-use, claude-code, ai-news, ai-workflow]
link: "https://www.aibyaakash.com/p/clicky"
gmail_thread: "19e47ae0bde4f946"
---

## Summary

Aakash Gupta argues that the chat window is the wrong interface for everyday AI help, using two launches from the same week: Clicky, a free macOS menu-bar app that sends a screenshot plus your spoken question to Claude and points at the answer on screen, and Google DeepMind's Magic Pointer, which puts Gemini behind the mouse cursor and ships in the new Android-based Googlebook laptops. The news round-up covers Gemini 3.5 Flash, Anthropic's reported compute deal with SpaceX, Claude for Small Business, xAI's Grok Build terminal agent, Claude Code's agent view, legal plugins for Claude Cowork and Codex in the ChatGPT mobile app.

## Key takeaways

- The cost of AI help is often the context switch, not the answer: leaving your tool, describing your screen in words and finding your place again makes people save up and forget questions. Screen-aware assistants that answer where you already are (voice plus screenshot, pointing at the control) cut a two-minute detour to about eight seconds.
- Clicky's pattern is simple to copy: a hotkey captures the screen and voice together, the model replies by voice and can mark an exact screen position, and a short rolling memory (last ten exchanges) lets follow-ups like "what about the other one" work.
- Screen-watching assistants raise data-handling questions; think twice before running one on a work machine with sensitive data or strict policies.
- For long-running coding agents, Claude Code's `/goal`, `/loop` and `/schedule` let you set a stop condition that the agent checks every cycle instead of babysitting it, and agent view lists all active sessions in one place.
- Agent output can be richer as HTML than Markdown (tables, SVGs, interactive layouts), a pattern worth trying when an agent produces reports.
- Grok Build matches Claude Code's feature list (plan mode, parallel subagents, 2M-token context) but sits behind a $300/month plan.

## Links

- [Clicky](https://clicky.so) — Free macOS app: hold Ctrl+Option, ask aloud, and Claude answers by voice using a screenshot of your screen, flying a pointer to the relevant control; Mac only for now. (not read: fetch limit)
- [Agent view in Claude Code](https://claude.com/blog/agent-view-in-claude-code) — Anthropic's research-preview dashboard that lists every active Claude Code session in one view, found by search because the email link is a redirect. (not read: fetch limit)
- [Google DeepMind's Magic Pointer and the Googlebook (9to5Google)](https://9to5google.com/2026/05/12/deepmind-googlebook-magic-pointer/) — News coverage of DeepMind's AI cursor research and the Googlebook laptops it ships on, found by search; the newsletter links DeepMind's own post through a redirect. (not read: fetch limit)

## Packages and tools

- [Clicky](https://clicky.so) — Voice plus screenshot assistant for macOS that points at answers on screen · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI; new agent view and `/goal`, `/loop`, `/schedule` commands · area: ai-llm
- [LogRocket Galileo](https://logrocket.com/) — Session-replay AI that surfaced React hydration errors in the author's test (sponsor) · area: observability
- [PostHog](https://posthog.com/) — Product analytics with the Max AI assistant; exception capture is opt-in · area: observability

## Worth learning next

- Try Claude Code's loop or schedule commands with an explicit stop condition on a long refactor or test-fixing task.
- Prototype a "screen-aware" helper for an internal tool: capture context automatically instead of making users describe it.

## Source

- Issue on the web: https://www.aibyaakash.com/p/clicky
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e47ae0bde4f946)
