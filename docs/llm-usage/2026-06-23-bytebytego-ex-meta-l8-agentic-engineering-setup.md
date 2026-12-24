---
title: "An Ex-Meta L8’s Agentic Engineering Setup"
source: "ByteByteGo"
date: 2026-06-23
topic: llm-usage
tags: [agentic-engineering, claude-code, git-worktrees, ai-code-review, agent-workflows, tmux]
link: "https://blog.bytebytego.com/p/an-ex-meta-l8s-agentic-engineering"
gmail_thread: "19ef524c6c653156"
---

## Summary

A guest post by Kun Chen, a former principal engineer at Meta, Microsoft and Atlassian, walking through his full
agent-driven workflow on a real feature (image input for an AI tutor app) from idea to merged PR. He works
terminal-first (WezTerm, tmux, Neovim), prompts by voice, plans complex work as interactive HTML instead of
markdown, hands big jobs to an overnight orchestrator, and pushes every change through an automated
review-and-E2E-evidence pipeline. The core idea: act like an engineering manager of agents, staying at the level
of "what to build and is it good".

## Key takeaways

- Run the reviewer agent in a fresh context window and demand end-to-end evidence, not just passing unit tests: 68% of the author's changes put through his review pipeline still had bugs.
- Delegate outcomes, not actions, and give the "why": "audit this module against our naming convention <doc>" beats "rename this variable" because the agent runs longer and stays aligned for the session.
- When an agent errs, don't take back control; fix the instructions (CLAUDE.md / AGENTS.md) or ask the agent to reflect and update them.
- Keep the workflow harness-agnostic and avoid vendor-only features like auto-managed memory, so switching to a better model costs nothing.
- Long tasks that overflow one context window work better as many small steps, each in a fresh context seeded with shared base context plus learnings, with automatic rollback of failed attempts and a token budget (Ralph-loop style).
- Parallelism needs two things: per-tab agent status in the terminal title and a managed pool of git worktrees that are reused and synced with main; with both he runs 5 to 10 tasks at once.
- Put repo-specific instructions in AGENTS.md for how the agent can exercise the real app, so it validates its own change before handing back.

## Links

- [WezTerm](https://wezterm.org/index.html) — GPU-accelerated, highly configurable cross-platform terminal emulator the author runs as a single frameless window. (not read: fetch limit)
- [oil.nvim](https://github.com/stevearc/oil.nvim) — Neovim plugin to browse and edit the file system as if it were a normal buffer. (not read: fetch limit)
- [neogit](https://github.com/neogitorg/neogit) — Magit-style git interface inside Neovim, used to scan diffs and do simple git operations. (not read: fetch limit)
- [snacks.nvim](https://github.com/folke/snacks.nvim) — Collection of small Neovim utilities; the author uses its picker to find files and grep the codebase. (not read: fetch limit)
- [OpenSuperWhisper](https://github.com/starmel/OpenSuperWhisper) — Free macOS dictation app that runs Whisper large-v3 turbo locally behind a hotkey. (not read: fetch limit)
- [Kun Chen on GitHub](https://github.com/kunchenguid) — The author's profile, home of his open-source agent tools (Lavish Editor, gnhf, no-mistakes, treehouse). (not read: fetch limit)
- [Tailscale](https://tailscale.com/) — Mesh VPN that puts his phone, laptop and PC on one private network so he can SSH into his tmux session remotely. (not read: fetch limit)

## Packages and tools

- [WezTerm](https://wezterm.org/index.html) — Fast, scriptable terminal emulator that behaves the same on macOS, Linux and Windows. · area: cli-terminal
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's CLI coding agent; his harness for Anthropic models. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent; his harness for non-Anthropic models. · area: ai-llm
- [Neovim](https://neovim.io/) — Terminal editor used for reviewing diffs and small edits next to the agent pane. · area: cli-terminal
- [oil.nvim](https://github.com/stevearc/oil.nvim) — Edit the file system like a buffer in Neovim. · area: cli-terminal
- [neogit](https://github.com/neogitorg/neogit) — Git status, diffs and simple operations inside Neovim. · area: cli-terminal
- [snacks.nvim](https://github.com/folke/snacks.nvim) — Neovim utility collection; picker for files and grep. · area: cli-terminal
- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer that holds all sessions, panes and tabs and lets him reattach from other devices. · area: cli-terminal
- [Zellij](https://github.com/zellij-org/zellij) — Modern tmux alternative mentioned as an option. · area: cli-terminal
- [OpenSuperWhisper](https://github.com/starmel/OpenSuperWhisper) — Local Whisper-based voice input for prompting by speech. · area: ai-llm
- [lavish-axi](https://www.npmjs.com/package/lavish-axi) — Lavish Editor: has the agent render plans and reviews as interactive HTML pages you can annotate by clicking elements. · area: ai-llm
- [gnhf](https://github.com/kunchenguid/gnhf) — "Good night, have fun": long-running orchestrator that splits a big objective into fresh-context steps with rollback and a token budget, leaving a branch plus notes.md. · area: ai-llm
- [no-mistakes](https://github.com/kunchenguid/no-mistakes) — Commits, rebases, runs agent peer review and self-correction, E2E tests with evidence, opens a PR and babysits CI, escalating only ambiguous decisions. · area: ai-llm
- [treehouse](https://github.com/kunchenguid/treehouse) — Manages a pool of reusable git worktrees synced with main so parallel agent tasks don't collide. · area: devops-infra
- [Tailscale](https://tailscale.com/) — Private mesh network for reaching his machines from his phone. · area: devops-infra
- [mosh](https://mosh.org/) — SSH-based mobile shell that survives flaky cellular connections. · area: cli-terminal

## Worth learning next

- Git worktrees and how to run several coding agents in parallel on one repo without conflicts.
- Building an agent-review gate for a Node.js service: fresh-context reviewer, E2E evidence, CI babysitting.
- Ralph-loop style orchestration for long refactors (fresh context per step, rollback, budgets).

## Source

- Issue on the web: https://blog.bytebytego.com/p/an-ex-meta-l8s-agentic-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef524c6c653156)
