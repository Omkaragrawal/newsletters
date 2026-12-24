---
title: "Inside How Anthropic Is Building the Next Claude | Alex Albert"
source: "Peter Yang (Behind the Craft)"
date: 2026-05-17
topic: llm-usage
tags: [claude, anthropic, agent-harness, ai-evals, ai-product]
link: "https://creatoreconomy.so/p/inside-how-anthropic-is-building-the-next-claude"
gmail_thread: "19e36467ed9bff9d"
---

## Summary

Peter Yang interviews Alex Albert, a research PM at Anthropic working on the next Claude model, about how the research team operates. Chapters cover treating each model as a product, building adaptive thinking, why Claude "dreams", the "if it's not a one-way door, it's essentially free" rule for decisions, using Claude Cowork to pressure-test docs, the eval process for new models, training Claude's character, and the consciousness question. The free part of the write-up covers how Anthropic picks capability bets and why model and harness must be designed together; takeaways on preparing your product for the next model and how research PMs work are behind the paywall.

## Key takeaways

- The model and its harness (system prompt plus tool setup) are coupled: the same model behaves differently in Claude, Cowork and Claude Code, so judge a model inside the harness you will ship.
- Anthropic chooses each model's big capability bets (for example coding, knowledge work) before pre-training, sourced from enterprise customer conversations and from its own staff hitting roadblocks.
- For your own AI product: test on the newest model and keep scaffolding minimal, because heavy scaffolding built around an older model's weaknesses becomes dead weight when the next model ships.
- Reversible decisions are cheap: unless a choice is a one-way door, make it quickly and move on.
- Anthropic has full-time researchers on Claude's possible consciousness; there is no official position, but the question is treated seriously as agents gain autonomy.

## Links

- [Episode on YouTube](https://www.youtube.com/watch?v=T4ieZPIEmd8) — The full interview video with chapters (adaptive thinking at 04:58, evals at 17:05, character training at 21:02, consciousness at 32:39). (not read: failed)
- [Episode on Spotify](https://open.spotify.com/episode/2Jja9cAAkCiUAvs5JB7PtB) — Audio version. (not read: failed)
- [Alex Albert on X](https://x.com/alexalbert__) — The guest's profile. (not read: failed)

## Packages and tools

- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's desktop agent for knowledge work, used here to pressure-test documents. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent. · area: ai-llm

## Worth learning next

- Evaluate prompts and agents in the exact harness you deploy (same system prompt, tools, context) rather than in a playground.
- Review your own LLM features for scaffolding that only exists to work around older model limits.

## Source

- Issue on the web: https://creatoreconomy.so/p/inside-how-anthropic-is-building-the-next-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e36467ed9bff9d)
