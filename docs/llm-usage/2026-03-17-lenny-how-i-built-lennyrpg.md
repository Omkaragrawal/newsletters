---
title: "How I built LennyRPG"
source: "Lenny's Newsletter"
date: 2026-03-17
topic: llm-usage
tags: [ai-prototyping, claude-code, prd, supabase, mcp, vibe-coding]
link: "https://www.lennysnewsletter.com/p/how-i-built-lennyrpg"
gmail_thread: "19cfbd97c7803dc1"
---

## Summary

Ben Shih, a non-technical growth designer at Miro, explains how he turned 300+ Lenny's Podcast transcripts into LennyRPG, a Pokémon-style browser game where you battle guests with product quiz questions. He walks through his six-step AI build flow (core idea, PRD, proof of concept, remaining features, polish, ship), the framework pivot from RPG-JS to Phaser, batch CLI tools for quiz and avatar generation, and a Supabase leaderboard set up through MCP. Lenny also releases his newsletter archive and transcripts as AI-friendly Markdown with an MCP server at LennysData.com.

## Key takeaways

- Spend most effort on the first two steps: a sketched core idea plus a PRD decide about 80% of how smooth the build is, and the PRD is what you point the agent back to when it drifts or context runs out.
- Let the AI write the PRD by interviewing you: ask it to ask questions (it asked 17), answer them (he dictated), then have it compile the PRD from the answers and the sketches.
- Split roles across tools: Claude Code as "lead engineer" for plans, architecture and finding open-source libraries; Codex for executing plan tasks accurately; Cursor Composer for small chores like JSON formatting and scripts.
- Ask the agent to search for an open-source starting point first, but pivot early when the framework fights your design (RPG-JS assumed inventory and weapon combat; Phaser fit quiz battles).
- For tricky libraries, have the agent keep a Markdown log of what it tried and what worked, so it can refer back as the codebase grows.
- Scale with generated CLI tools, not manual work: one script enriched transcripts from the RSS feed and generated 5 questions per episode as JSON through the OpenAI API in about 20 minutes; another generated 250+ consistent avatars once the prompt was tuned in the OpenAI Playground. Still check outputs by hand for edge cases.
- Use MCP for backend setup: with Supabase MCP, describing "a leaderboard synced with Supabase" let Claude Code create the project and apply migrations itself.
- Polish systematically: run a review skill over the codebase, and list every UI issue in a Markdown file for the AI to fix one by one.

## Links

- [LennyRPG](https://www.lennyrpg.fun/) — The finished game: explore a pixel map, meet podcast guests and win quiz battles to collect them. (not read: fetch limit)
- [LennysData.com](https://www.lennysdata.com/) — Lenny's newsletter archive and podcast transcripts as Markdown files, with an MCP server and GitHub repo (full set for paid subscribers). (not read: fetch limit)
- [Lenny's post sharing all podcast transcripts](https://www.linkedin.com/posts/lennyrachitsky_here-are-the-full-transcripts-from-all-320-activity-7417011928159629313-am-q) — The original LinkedIn post releasing the transcripts. (not read: failed)
- [RPG-JS](https://github.com/RSamaium/RPG-JS) — The open-source RPG framework he started with before pivoting. (not read: fetch limit)
- [Phaser](https://phaser.io/) — The 2D HTML5 game framework he switched to. (not read: fetch limit)
- [Modular game worlds in Phaser 3 (tilemaps, part 1)](https://medium.com/@michaelwesthadley/modular-game-worlds-in-phaser-3-tilemaps-1-958fc7e6bbd6) — Medium tutorial with a reusable open-source map template that sped up the Phaser map setup. (not read: fetch limit)
- [OpenGameArt.org](https://opengameart.org/) — Open-licence game audio library Claude Code found and wired in for map, battle, victory and defeat music. (not read: fetch limit)
- [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) — Curated list of Claude skills where he got the code review skill used for QA. (not read: fetch limit)

## Packages and tools

- [phaser](https://www.npmjs.com/package/phaser) — HTML5 2D game framework for desktop and mobile browsers · area: frontend-ui
- [RPG-JS](https://github.com/RSamaium/RPG-JS) — Framework for browser RPGs built around maps, inventory and combat · area: frontend-ui
- [Supabase MCP server](https://github.com/supabase-community/supabase-mcp) — Lets an agent create Supabase projects and apply migrations (`create_project`, `apply_migration`) · area: ai-llm
- [Supabase](https://supabase.com/) — Postgres backend used for the real-time leaderboard · area: databases-orms
- [Vercel](https://vercel.com/) — Hosting used to deploy the game · area: devops-infra
- [Claude Code](https://github.com/anthropics/claude-code) — Used as lead engineer for planning, library search and CLI tools · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent used to execute plan tasks · area: ai-llm
- [Cursor](https://cursor.com/) — Editor whose Composer model handled small tasks like JSON and RSS scripts · area: ai-llm
- [Wispr Flow](https://wisprflow.ai/) — Voice dictation used to answer the AI's PRD questions · area: utilities

## Worth learning next

- Writing batch-generation CLIs in Node.js against an LLM API: rate limits, retries, JSON schema validation of outputs.
- The interview-me-then-write-the-PRD prompt pattern for design docs at work.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-built-lennyrpg
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfbd97c7803dc1)
