---
title: "Spotify's Claude Code Token Trick, Tested: The Real Savings"
source: "AI by Aakash"
date: 2026-11-10
topic: llm-usage
tags: [claude-code, llm-cost, prompt-caching, coding-agents]
link: "https://www.aibyaakash.com/p/spotifys-90-trick"
---

## Summary
The deep dive tests a widely shared Spotify trick for cutting Claude Code token use: a plugin that stops the main model from reading any file over 350 lines in full and hands that read to a cheaper model. The author shows that about 94% of a coding-agent bill on a large codebase went to reading (mostly cache writes), then tests a prompt sentence and the hook on two codebases. Savings were large when the model had to read whole files, but inside the Claude Code harness, which already searches for the few lines it needs, the tricks often added cost. A news section also compares frontier models on product tasks and finds small quality gaps but a roughly 24x cost jump for max effort.

## Key takeaways
- Token bills have four parts: input, cache write, cache read and output; in this test reading dominated and output was only about 6%.
- Delegating big-file reads to a cheaper model cut costs 76-87% on a codebase with very large files.
- On the author's own repos, a simple prompt sentence saved 53% while the Spotify hook cost more, so results depend on the codebase.
- In a harness with file search, these tricks added 19-36% cost; they matter most for API-built agents without search, code reviews and migrations.
- Share settings across a team by committing the instruction to CLAUDE.md and the hook to the repo's settings file.
- Check cheap answers before trusting a saving: one early "91% saving" was the model refusing the task.

## Worth learning next
- Give your own API-based agents a grep or search tool instead of sending whole files, and measure the token difference.
- Learn how prompt caching is priced (write vs read) so you can structure long prompts to be cache-friendly.
