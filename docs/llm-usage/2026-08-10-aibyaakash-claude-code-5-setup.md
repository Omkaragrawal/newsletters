---
title: "Claude Code 5."
source: "AI by Aakash"
date: 2026-08-10
topic: llm-usage
tags: [claude-code, claude-md, context-engineering, system-prompts, ai-news]
link: "https://www.aibyaakash.com/p/claude-code-5"
gmail_thread: "19fe7fc6c9d6d843"
---

## Summary

The deep dive starts from Anthropic's report that it cut about 80% of Claude Code's system prompt for the Claude 5 models and got better results, and argues that power users' elaborate CLAUDE.md files, skills and memory setups are now patches for older models' mistakes. It gives three changes to make: rebuild customisations from a safe-mode baseline, move CLAUDE.md content into skills, and prompt for outcomes instead of steps. Before that, a weekly news section strongly criticises Google's Gemini products and leadership change and lists releases, funding and tools.

## Key takeaways

- Instructions written for last year's model can hold back this year's: run your most common task in Claude Code's safe mode (customisations off) and compare; anything the bare model already gets right is an instruction to delete.
- Slim CLAUDE.md, because all of it is read on every goal; run /doctor to find irrelevant context and move workflow-specific guidance into skills that load only when needed.
- With the 5-series models, state the task, guardrails and completion criteria and let the model choose the steps; the author found outcome-focused prompts won in every head-to-head he ran.
- Do a periodic subtraction pass on AI setups, and remove one-off helper skills afterwards to avoid skill bloat.
- Claude Code sessions can now message each other directly, so you can ask two sessions to coordinate instead of copy-pasting between them.

## Links

### Deep dive

- [The new rules of context engineering for Claude 5 generation models (Anthropic)](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) — Anthropic's guidance behind the 80% system-prompt cut: smaller prompts and less stale instruction for the new models. (not read: fetch limit)
- [Anthropic says it cut 80 percent of Claude Code's system prompt (The Decoder)](https://the-decoder.com/anthropic-says-it-cut-80-percent-of-claude-codes-system-prompt-because-fable-5-models-want-a-smaller-system-prompt/) — News report on the same change. (not read: fetch limit)

### News and tools

- [Introducing Muse Code and Muse Spark 1.2 (Meta)](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) — Meta's coding agent and model, said to score just behind Opus 5 on Terminal-Bench 2.1. (not read: fetch limit)
- [NVIDIA Alpamayo 2 Super (NVIDIA)](https://blogs.nvidia.com/blog/alpamayo-2-super/) — Open 32B reasoning model for autonomous vehicles; the issue notes Uber dropped its own training effort and committed to 100,000 Nvidia-platform Level 4 vehicles from 2027. (not read: fetch limit)
- [Not Diamond Code](https://www.notdiamond.ai/blog/not-diamond-code-intelligent-model-routing-for-coding-agents) — A model router aimed at long-horizon coding agents, picking models per step to control cost. (not read: fetch limit)
- The other items (Google moving Jeff Dean and Demis Hassabis, Sergey Brin overseeing Gemini, AI-designed viruses, non-invasive brain decoding at about 45% meaning accuracy, Wispr Flow's notetaker, Claude Code cross-session messaging, Bolt.new templates, Seedance 2.5 on Higgsfield, Sapiom's $35M raise, Helena, Arcads Mark, Superblocks 3.0) are only linked through tracking redirects in the email. (not read: failed)

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's terminal coding agent; safe mode, /doctor and skills are the levers discussed · area: ai-llm
- [Zapier SDK](https://zapier.com) — SDK that lets code call 9,000+ connected apps without writing OAuth flows (sponsor; used to build a link auditor) · area: utilities
- [Not Diamond Code](https://code.notdiamond.ai/docs/) — Model router for coding agents · area: ai-llm
- [Muse Code](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) — Meta's terminal coding agent · area: ai-llm
- [Alpamayo 2 Super](https://huggingface.co/nvidia/Alpamayo2-Super) — NVIDIA's open AV reasoning model · area: ai-llm

## Worth learning next

- Audit your own CLAUDE.md: baseline a common task in safe mode, then keep only instructions that change the result.
- Turn repeated workflow instructions into on-demand skills.

## Source

- Issue on the web: https://www.aibyaakash.com/p/claude-code-5
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fe7fc6c9d6d843)
