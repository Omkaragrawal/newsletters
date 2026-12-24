---
title: "Build a Retro Game with Claude Code in 20 Minutes"
source: "Peter Yang (Behind the Craft)"
date: 2026-01-21
topic: llm-usage
tags: [claude-code, vibe-coding, spec-driven-development, ai-assisted-coding]
link: "https://creatoreconomy.so/p/build-a-retro-game-with-claude-code-in-20-min"
gmail_thread: "19be118f212e3424"
---

## Summary

Peter Yang walks through vibe coding a vertical-scrolling retro space shooter (enemy waves, power-ups, boss fights) with Claude Code, a project he builds with his young child. The free part of the email covers the first steps: an empty project folder opened in Cursor with Claude Code running in its terminal, letting Claude search for and then catalogue free pixel-art assets dropped into the folder, and starting a spec with Claude's AskUserQuestion tool. The video tutorial continues with building the MVP, debugging the boss battle and shipping through GitHub and Vercel; the written guide past the spec step is cut off in the email, and the video and earlier-game links are tracking redirects that couldn't be resolved.

## Key takeaways

- Draft a spec before building: have Claude interview you with its AskUserQuestion tool, then build an MVP and iterate, rather than prompting the whole game at once.
- Give the agent its raw materials in the workspace (an asset pack dragged into the folder) and ask it to inventory what is usable; it maps sprites to player, enemies, projectiles, power-ups and backgrounds itself.
- The author runs `claude --dangerously-skip-permissions` in a fresh, empty folder to avoid approval prompts; that flag removes the safety net, so keep it to throwaway directories (or a container) with nothing valuable in reach.
- Voice dictation lowers the barrier for people who can't type fast; the agent loop is otherwise plain chat.
- The flow ends with a deploy step (GitHub repo plus Vercel), so even a toy project goes from prompt to a public URL in one sitting.

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent used to spec, build and debug the game; AskUserQuestion drives the spec interview. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor whose terminal hosts the Claude Code session. · area: ai-llm
- [Vercel](https://vercel.com/) — Hosting used to ship the finished browser game from GitHub. · area: devops-infra
- [Wispr Flow](https://wisprflow.ai/) — Voice dictation app suggested for dictating prompts. · area: utilities
- [Replit](https://replit.com/) — Sponsor; builds native mobile apps from prompts and handles App Store submission. · area: ai-llm
- [OpenGameArt](https://opengameart.org/) — Free game-asset site Claude is expected to find. · area: frontend-ui
- [itch.io](https://itch.io/) — Indie game marketplace that also hosts free asset packs. · area: frontend-ui

## Worth learning next

- Spec-first workflows with coding agents: interview, write a spec file, then implement in small verified steps.
- Running Claude Code with skipped permissions safely inside a Docker dev container.
- A small canvas game loop in TypeScript (update/render tick, collision checks) to understand what the agent generates.

## Source

- Issue on the web: https://creatoreconomy.so/p/build-a-retro-game-with-claude-code-in-20-min
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be118f212e3424)
