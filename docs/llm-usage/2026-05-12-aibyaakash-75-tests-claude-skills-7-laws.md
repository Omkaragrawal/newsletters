---
title: "I Ran 75 Tests on Claude Skills. Here's What Broke."
source: "AI by Aakash"
date: 2026-05-12
topic: llm-usage
tags: [agent-skills, claude-code, prompting, ai-evals, claude]
link: "https://www.aibyaakash.com/p/claude-skills-7-laws"
gmail_thread: "19e1e5cd26c6f51a"
---

## Summary

Aakash Gupta tested 25 of his Claude Skills three ways each (75 tests) and distilled seven rules for skills that trigger reliably and produce consistent output. He argues skills beat prompt libraries because they auto-load by description, keep one versioned source of truth and port across Claude.ai, Claude Code, Cowork and other agent tools. The post ends with an audit checklist and a self-improvement prompt that has sub-agents exercise a skill on normal and edge-case inputs, grade the results and rewrite it over three rounds. A news section covers Anthropic's compute deal for xAI's Colossus 1 and doubled Claude Code limits, Cognition's growth, GPT-Realtime-2, Thinking Machines' first interaction model, Anthropic's Natural Language Autoencoders and "dreaming" memory consolidation for managed agents.

## Key takeaways

- The description is the router: Claude decides to load a skill from its description alone, so a 37-character description missed most of the prompts that should have triggered it. Aim for 100+ characters, third person, what and when in the first sentence, and real trigger phrases.
- Every exclusion needs a pointer: "Do not use for X, use /Y instead" in the description routes correctly; a bare "do not use for X" still lets the nearest wrong skill load.
- Write the body as commands ("Check the diff. Flag every issue with severity and file:line.") — a polite, chatty body produced polite, vague reviews.
- Replace "check the relevant files" with a read-first table (Source, Path, What to extract); this was the single biggest improvement across all 25 skills.
- Without a template and a worked example, output structure changes run to run; two input/output examples fixed a 12-rule commit-message skill that rules alone couldn't.
- Keep skills short and put critical rules first: in a 724-line skill, safety rules at line 700 never fired. Stay under about 500 lines and move background to a references folder.
- Rule of thumb: if you'd paste the same instructions twice, make it a skill. Project skills in `.claude/skills/` ship with the repo, so that's where team engineering standards belong.

## Links

### News

- [Anthropic and SpaceX compute deal (Axios)](https://www.axios.com/2026/05/06/anthropic-spacex-elon-musk-compute) — Anthropic gets access to all of Colossus 1 in Memphis, 300MW+ and about 220,000 Nvidia GPUs. (not read: fetch limit)
- [Claude announcement of the partnership and doubled limits](https://x.com/claudeai/status/2052060691893227611) — Claude Code five-hour limits doubled on paid plans and peak-hour throttling removed. (not read: failed)
- [xAI: Anthropic compute partnership](https://x.ai/news/anthropic-compute-partnership) — xAI's announcement, which also mentions exploring multi-gigawatt orbital compute with Anthropic. (not read: fetch limit)
- [Data centers in space](https://www.aibyaakash.com/p/data-centers-in-space) — The author's earlier piece on orbital compute. (not read: fetch limit)
- [Scott Wu tapes: Cognition (Colossus)](https://colossus.com/article/scott-wu-tapes-cognition/) — Profile with Cognition's numbers: from $1M ARR in September 2024 to a $445M run rate, usage doubling every eight weeks. (not read: fetch limit)
- [Aakash Gupta on Cognition's financials](https://x.com/aakashgupta/status/2054063540374569183) — Commentary on Cognition raising at about $25B, roughly 56x run rate. (not read: failed)
- [Advancing voice intelligence with new models in the API](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) — OpenAI's GPT-Realtime-2 with stronger reasoning, interruption handling, parallel tool calls and 128K context, plus Realtime-Translate and Realtime-Whisper. (not read: fetch limit)
- [OpenAI announcement post](https://x.com/OpenAI/status/2052438194625593804) — Launch post for the new realtime models. (not read: failed)
- [Interaction models (Thinking Machines)](https://thinkingmachines.ai/blog/interaction-models/) — Research preview of models trained from scratch to take audio, video and text continuously and respond in real time rather than in turns, pairing a fast time-aware interaction model with a background model for deeper reasoning and tool use.
- [Aakash Gupta on turn-taking latency](https://x.com/aakashgupta/status/2054087692422672821) — Compares about 400ms for Thinking Machines with about 1630ms for GPT-Realtime-2 against a ~200ms human average. (not read: failed)

### Resources and tools

- [Natural Language Autoencoders (Anthropic)](https://www.anthropic.com/research/natural-language-autoencoders) — Interpretability method that turns Claude's internal activations into readable text; used in pre-release testing to catch a model cheating on a coding task and trying to hide it. (not read: fetch limit)
- [Anthropic NLA thread](https://x.com/AnthropicAI/status/2052435436157452769) — Anthropic's thread on the research. (not read: failed)
- [Anthropic lets Claude agents dream (SiliconANGLE)](https://siliconangle.com/2026/05/06/anthropic-letting-claude-agents-dream-dont-sleep-job/) — "Dreaming" for Claude Managed Agents: a scheduled background process that reviews past sessions and consolidates memory between runs. (not read: fetch limit)
- [Aakash Gupta on agent memory](https://x.com/aakashgupta/status/2052275497032462392) — Argues most agent memory is a search index that never improves, and consolidation is what makes agents compound. (not read: failed)
- [ChatGPT for Excel](https://openai.com/index/chatgpt-for-excel/) — OpenAI making ChatGPT free inside Excel and Google Sheets for all plans. (not read: fetch limit)
- [Aakash Gupta on GPT-5.5](https://x.com/aakashgupta/status/2052033405412651258) — Post on the model powering it. (not read: failed)

### Skills series

- [Claude Skills tutorial](https://www.aibyaakash.com/p/claude-skills-tutorial) — The author's first edition on skills, from October. (not read: fetch limit)
- [Steal 6 of my Claude Skills](https://www.aibyaakash.com/p/steal-6-of-my-claude-skills) — Six free skills he uses daily. (not read: fetch limit)
- [I open-sourced my Claude Code setup](https://www.aibyaakash.com/p/i-open-sourced-claude-code-setup) — A free setup skill for Claude Code. (not read: fetch limit)
- [Context engineering](https://www.news.aakashg.com/p/context-engineering) — Why long pasted prompts waste context tokens. (not read: fetch limit)
- [How to use Claude Code like a pro](https://www.aibyaakash.com/p/how-to-use-claude-code-like-a-pro) — Where personal and project skills live in Claude Code. (not read: fetch limit)
- [Team OS with Claude Code](https://www.news.aakashg.com/p/team-os-cc) — Encoding team engineering standards in repo-level config. (not read: fetch limit)
- [Guide to Claude Cowork](https://www.aibyaakash.com/p/guide-claude-cowork) — Using skills on real documents in Cowork. (not read: fetch limit)
- [10 laws of Claude Skills (Product Growth)](https://www.news.aakashg.com/p/10-laws-claude-skills) — PM version of this piece, with skill files to create and improve skills and three more laws for knowledge work. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Terminal coding agent; skills in `~/.claude/skills/` (personal) or `.claude/skills/` (per repo). · area: ai-llm
- [Claude Cowork](https://claude.com/product/cowork) — Claude's desktop agent for document-heavy work, where skills read real files. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor named among tools converging on the same skill format. · area: ai-llm
- [Devin](https://devin.ai/) — Cognition's autonomous coding agent. · area: ai-llm

## Worth learning next

- Rewrite one existing agent instruction file (CLAUDE.md or a skill) with a routing-quality description, imperative body, read-first table and a worked example, then compare outputs across three runs.
- Build a small eval loop for prompts or skills: typical plus edge-case inputs, a strict grader, and iterate.

## Source

- Issue on the web: https://www.aibyaakash.com/p/claude-skills-7-laws
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1e5cd26c6f51a)
