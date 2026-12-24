---
title: "Google Wants to Buy Your Private Repos for AI Training."
source: "Last Week in Plain English"
date: 2026-06-09
topic: llm-usage
tags: [agents-md, coding-agents, software-quality, ai-security, ai-news]
link: "https://ipenewsletter.substack.com/p/google-wants-to-buy-your-private"
gmail_thread: "19eabba74b5fb85e"
---

## Summary

A weekly AI-and-dev roundup built around one theme: the "more data, better models" assumption is wearing thin. Google has been offering Android developers money for non-exclusive access to their private codebases, which the author reads as public training data running out. Two independent studies test whether AGENTS.md/CLAUDE.md files help coding agents, and find auto-generated ones hurt while hand-written ones help a little. A Tricentis survey finds 60% of organisations still ship untested code, now mostly by choice. Shorter items cover an Instagram takeover via Meta's support chatbot, Anthropic's open-source security harness, Microsoft's MAI models and Elixir 1.20's gradual typing.

## Key takeaways

- Delete auto-generated `/init` context files: in the ETH Zurich study they cut task success by ~2-3% versus no file, while hand-written files added only ~4%; agents follow these files so literally that extra tool and test mentions turn into busywork.
- Measure context files by total cost, not output tokens: a hand-written AGENTS.md cut median runtime ~29% and output tokens ~17% in one study, yet the other found total inference cost up 20%+ because the file rides in every session's context.
- Write AGENTS.md as a decision tree of non-obvious knowledge ("if you touch auth, read AUTH.md"), exact commands, known gotchas and odd environment setup; drop "Architecture overview" and "Code style" sections an agent can infer.
- 60% of organisations ship untested code (63% in 2025); 32% do it knowingly under speed pressure and 30% because AI-generated volume swamps QA; 1 in 5 lose over $1M a year to poor quality.
- An LLM support agent with account-recovery powers is an attack surface: attackers simply asked Meta's assistant to send reset codes to their own email, hijacking 20,000+ Instagram accounts.
- Library authors now ship for agents too: CLIs agents can call, context that says when to use the tool, and marketplace manifests so plugins are discoverable.

## Links

### Headlines

- [Google is quietly buying code from Play Store developers to train AI](https://404media.co/google-is-quietly-buying-code-from-play-store-developers-to-train-ai/) — Google's "confidential content offer pilot" pays Android developers for non-exclusive access to private code; the email avoids saying AI, but its linked page is about partnerships to improve Google's AI products. (not read: fetch limit)
- [Evaluating AGENTS.md: are repository-level context files helpful for coding agents? (arXiv:2602.11988)](https://arxiv.org/abs/2602.11988) — ETH Zurich and LogicStar.ai test four agent/model setups on SWE-bench Lite and a new 138-issue AGENTbench with no file, an LLM-generated file and a developer-written file; generated files lower success and all files raise cost and steps. (not read: fetch limit)
- [On the impact of AGENTS.md files on the efficiency of AI coding agents (arXiv:2601.20404)](https://arxiv.org/abs/2601.20404) — Runs Codex and Claude Code on 124 PRs across 10 repos with and without a developer-written AGENTS.md; runtime and output tokens drop with similar completion rates. (not read: fetch limit)
- [Tricentis 2026 Quality Transformation Report](https://www.tricentis.com/news/2026-quality-transformation-report) — Survey of 2,501 engineering leaders: 60% deploy untested code, increasingly by deliberate choice, and 83% say they trust agentic AI with release decisions. (not read: fetch limit)

### TidBits

- [Hackers hijacked Instagram accounts by tricking Meta AI support chatbot](https://techcrunch.com/2026/06/01/hackers-hijacked-instagram-accounts-by-tricking-meta-ai-support-chatbot-into-granting-access/) — Attackers asked the support assistant to reset passwords and send codes to attacker-controlled email; Meta confirmed 20,000+ accounts affected. (not read: fetch limit)
- [Google's AI search results will now turn to Reddit for expert advice](https://engadget.com/2166393/google-ai-search-results-will-now-turn-to-reddit-for-expert-advice) — AI Overviews and AI Mode now show Reddit and forum posts in "Expert Advice" panels with usernames and subreddits. (not read: fetch limit)
- [Defending code reference harness (Anthropic)](https://github.com/anthropics/defending-code-reference-harness) — Open-source Claude Code harness that runs threat modelling, static scanning, triage and patching as agents, each sandboxed with egress limited to the Claude API; start with `/quickstart`. (not read: fetch limit)
- [Microsoft Build 2026: MAI keynote transcript](https://microsoft.ai/news/microsoft-build-2026-mai-keynote-transcript/) — Microsoft's seven in-house models from Build 2026, including MAI-Thinking-1 (reasoning, trained without distillation) and MAI-Code-1-Flash (5B coding model in Copilot), plus Frontier Tuning for enterprise RL fine-tuning. (not read: fetch limit)
- [Elixir v1.20.0 released](https://elixir-lang.org/blog/2026/06/03/elixir-v1-20-0-released) — Elixir becomes gradually typed: the compiler infers types across the codebase without annotations and reports dead code and guaranteed runtime errors with very few false positives. (not read: fetch limit)

## Packages and tools

- [defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness) — Anthropic's agent pipeline for finding and fixing vulnerabilities with Claude Code, sandboxed per agent. · area: security
- [Elixir](https://github.com/elixir-lang/elixir) — v1.20 adds whole-program type inference (gradual typing) with no annotations required. · area: runtime
- [Claude Code](https://github.com/anthropics/claude-code) — One of the agents tested in both AGENTS.md studies. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, also tested in both studies. · area: ai-llm

## Worth learning next

- Audit your own CLAUDE.md/AGENTS.md: keep only commands, gotchas and conditional pointers, then compare agent runs with and without it on a few real tasks.
- Threat-model any LLM agent that can change accounts or send codes: which actions need out-of-band verification, and how prompt injection reaches them.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/google-wants-to-buy-your-private
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eabba74b5fb85e)
