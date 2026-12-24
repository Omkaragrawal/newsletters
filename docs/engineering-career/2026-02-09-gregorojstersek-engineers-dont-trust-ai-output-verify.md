---
title: "96% Engineers Don't Fully Trust AI Output, Yet Only 48% Verify It"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-02-09
topic: engineering-career
tags: [ai-coding, code-review, developer-survey, ai-adoption, accountability]
link: "https://newsletter.eng-leadership.com/p/96-engineers-dont-fully-trust-ai"
gmail_thread: "19c4061a34037a7f"
---

## Summary

Gregor walks through Sonar's State of Code developer survey (1,149 people who write code or manage engineers, run in October 2025) and adds his own view. Most engineers use AI daily and say they don't fully trust its output, yet only about half always check AI-assisted code before committing it. He argues that reviewing and validating code is now the most important engineering skill, that accountability for AI output stays with the engineer, and that companies should give engineers the tools they ask for so they stop using personal accounts. The web post is now paywalled; this note is from the full email.

## Key takeaways

- The verification gap: 96% don't fully trust AI-generated code but only 48% always check it before committing, which is why reviewers end up doing the heavy lifting on low-quality AI PRs. Check your own diff before opening a PR; the accountability is yours, not the model's.
- 72% of engineers who have tried AI use it every day; respondents say 42% of their code is AI-generated or assisted today and expect 65% by 2027.
- 61% say AI often produces code that looks correct but isn't reliable, and 61% say it takes a lot of effort to get good code out of it. Output improves with more guardrails: precise prompts, added context and constraints, and opinionated frameworks (the post cites Rails and Angular) that give the model clear patterns.
- Top use cases are writing documentation and explaining existing code; AI is used most on prototypes and non-critical production software, but customer-facing and business-critical work is close behind. Internal tools are a strong fit because they can be throwaway.
- Respondents rank code quality review and validation as the top skill for the AI era, followed by efficient prompting.
- Teams use 4 AI tools on average (3 is the most common); GitHub Copilot and ChatGPT lead, then Claude Code, Gemini and Cursor, with Claude Code used most in smaller companies.
- 35% use AI through personal accounts and 57% worry about leaking sensitive company or customer data; leaders should provide the tools most of the team asks for.

## Links

- [State of Code Developer Survey report (Sonar)](https://www.sonarsource.com/blog/ai-coding-trust-gap/) — Sonar's write-up of its survey of 1,149 developers on AI coding: high daily use, low trust, and a gap between distrust and actually verifying the code. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant, the most used tool in the survey · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's agentic coding CLI, most popular in smaller companies in the survey · area: ai-llm
- [Cursor](https://cursor.com) — AI-first code editor · area: ai-llm
- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent and app, which the author liked in his own tests · area: ai-llm

## Worth learning next

- Build a personal pre-PR checklist for AI-assisted diffs (run tests, read every changed line, check edge cases and data exposure) and use it on every Node.js change.
- Set team guardrails for AI code: CLAUDE.md or AGENTS.md rules, lint and type checks in CI, and a policy on which AI tools and accounts may touch company code.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/96-engineers-dont-fully-trust-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c4061a34037a7f)
