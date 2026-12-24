---
title: "When AI Writes the Code… Who Takes Responsibility? | DEV Digest"
source: "DEV Community"
date: 2026-03-13
topic: llm-usage
tags: [digest, ai-assisted-coding, claude-code, structured-output, accountability]
link: ""
gmail_thread: "19ce3519b6d0cd9b"
---

## Summary

A DEV Community digest led by an essay on who owns code that an AI assistant wrote. The other useful posts are a planning prompt that makes Claude Code think before it edits files, and a piece on why asking an LLM to "reply in JSON" is not a reliable way to get structured data. The rest are WeCoded challenge career stories and DEV's weekly top-7 roundup. The auth platform sponsor slot is left out. The fetch budget was used up when this note was written, so the posts were not opened; summaries come from the digest's teasers.

## Key takeaways

- Using an AI assistant does not move responsibility for the code: the engineer who merges it still owns its bugs, security and behaviour, so review AI output as you would a junior colleague's pull request.
- Make a coding agent plan before it writes: a prompt that asks for a plan to be approved first catches wrong assumptions before they turn into diffs.
- "Return JSON" in a prompt is a request, not a contract. Validate the reply against a schema, or use the provider's structured-output or tool-calling mode, and decide what happens when parsing fails.

## Links

- [When AI Writes the Code… Who Takes Responsibility?](https://dev.to/subhrangsu90/when-ai-writes-the-code-who-takes-responsibility-19fc) — A developer's late-night reflection on who answers for code an AI assistant produced, starting from a personal story. (not read: fetch limit)
- [What Quitting My Job Taught Me About Tech](https://dev.to/konark_13/what-quitting-my-job-taught-me-about-tech-3no0) — A WeCoded challenge entry on lessons from leaving a job. (not read: fetch limit)
- [I Made Claude Code Think Before It Codes. Here's the Prompt.](https://dev.to/_vjk/i-made-claude-code-think-before-it-codes-heres-the-prompt-bf) — Shares a prompt that makes Claude Code reason and plan before it scaffolds features or writes tests, to cut fast but wrong output. (not read: fetch limit)
- [Unboxable in Tech](https://dev.to/pascal_cescato_692b7a8a20/unboxable-in-tech-2knm) — A WeCoded challenge entry about a career that doesn't fit a single job category. (not read: fetch limit)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1889) — The DEV editorial team's weekly picks. (not read: fetch limit)
- [Why Asking an LLM for JSON Isn't Enough](https://dev.to/dev-in-progress/why-asking-an-llm-for-json-isnt-enough-1n8a) — Explains why prompting alone doesn't guarantee valid structured data from an LLM and what to do about it. (not read: fetch limit)
- [The Enablers Who Helped Me Code Forward](https://dev.to/ujja/the-enablers-who-helped-me-code-forward-cai) — A WeCoded challenge entry thanking the people who helped the author's coding career. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's coding agent CLI; one post shares a plan-first prompt for it. · area: ai-llm

## Worth learning next

- Structured output in a Node.js service: validate LLM replies with a schema library such as Zod and retry or fall back on failure.
- A team rule for AI-written pull requests: who reviews them, and what tests must exist before merge.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce3519b6d0cd9b)
