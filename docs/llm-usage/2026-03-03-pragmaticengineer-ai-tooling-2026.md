---
title: "AI Tooling for Software Engineers in 2026"
source: "The Pragmatic Engineer"
date: 2026-03-03
topic: llm-usage
tags: [developer-survey, ai-coding-agents, claude-code, cursor, ai-adoption, ai-tools]
link: "https://newsletter.pragmaticengineer.com/p/ai-tooling-2026"
gmail_thread: "19cb4787b9102b01"
---

## Summary

Gergely Orosz reports on a survey of 906 Pragmatic Engineer readers (median 11 to 15 years of experience, mostly Europe and the US) about which AI tools they use and how they feel about them. Claude Code went from launch in May 2025 to the most-used coding tool in about eight months, Anthropic's Opus and Sonnet models are mentioned more than every other model combined, and AI use is now near universal. The data also shows agent use rising, tool choice tracking company size, and Claude Code as the most loved tool. A longer report for paid subscribers is linked at the end.

## Key takeaways

- Adoption is mainstream: 95% use AI tools at least weekly, 75% use AI for at least half their engineering work, and 56% do 70% or more of their work with AI.
- 55% regularly use AI agents, led by staff+ engineers (63.5%) ahead of regular engineers (49.7%), directors and VPs (51.9%) and managers (46.1%); common uses are code review, chores, bug investigation and debugging.
- Agent users are nearly twice as likely to feel excited about AI (61% vs 36%), and non-users twice as likely to be sceptical (22% vs 11%).
- Company size drives tool choice more than preference: 75% of the smallest companies use Claude Code, while 10K+ companies lean to GitHub Copilot (56%) through enterprise procurement; big companies also build internal agents (Block's Goose, Google's Jetski and Cider).
- Most people use several tools: 70% use two to four, 15% use five or more; a common setup is Claude Code in a terminal next to an IDE for reviewing its changes.
- Claude Code is the most loved tool (46%), then Cursor (19%) and GitHub Copilot (9%); Codex already has about 60% of Cursor's usage despite not existing in the previous survey.
- About 1 in 8 just use their company's default model, so a cheap default model quietly limits what those engineers get from AI.

## Links

- [AI coding tools survey, 2023](https://newsletter.pragmaticengineer.com/p/ai-coding-tools) — The earlier survey, when GitHub Copilot and ChatGPT dominated, comparing reported gains with past shifts like IDEs and Stack Overflow.
- [The impact of AI on software engineers in 2026, part 1](https://newsletter.pragmaticengineer.com/p/the-impact-of-ai-on-software-engineers-2026) — Same survey's findings on cost and limits: about 30% have hit usage limits and many companies pay around $100 to $200 per engineer a month for top plans.
- [The impact of AI on software engineers in 2026, part 2](https://newsletter.pragmaticengineer.com/p/ai-impact-on-software-engineers-part-2) — Second part of the survey analysis on how AI affects different engineers. (not read: fetch limit)
- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Deep dive into the history and engineering of Claude Code. (not read: fetch limit)
- [Real-world engineering challenges: building Cursor](https://newsletter.pragmaticengineer.com/p/cursor) — Interview-based deep dive on Cursor's stack; for example it keeps its code index current without storing source by comparing client and server Merkle trees every few minutes and re-indexing only changed files.
- [How Codex is built](https://newsletter.pragmaticengineer.com/p/how-codex-is-built) — Deep dive on OpenAI's coding agent. (not read: fetch limit)
- [Data vs hype: how orgs actually win with AI (Pragmatic Summit)](https://newsletter.pragmaticengineer.com/i/189035949/1-data-vs-hype-how-orgs-actually-win-with-ai) — Laura Tacho's summit talk on AI adoption data, which the survey numbers echo. (not read: fetch limit)
- [How developers used AI tools in 2024](https://newsletter.pragmaticengineer.com/i/146678491/how-developers-use-ai-tools) — The 2024 survey where only one or two people tried early agents. (not read: fetch limit)
- [Google devs to use Jetski](https://newsletter.pragmaticengineer.com/i/179478823/google-devs-to-use-jetski-a-custom-antigravity) — Google's internal version of Antigravity. (not read: fetch limit)
- [Cider, Google's internal IDE](https://newsletter.pragmaticengineer.com/i/174937901/ide) — Background on Google's in-house IDE. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/overview) — Anthropic's terminal-first coding agent, now the most used and most loved tool in the survey · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — Oldest tool on the list (2021); usage flat at about 46%, strongest at large companies · area: ai-llm
- [Cursor](https://cursor.com/) — Agent-powered IDE, mentions up about 35% in nine months · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, at about 60% of Cursor's usage · area: ai-llm
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's command-line agent, used by about 10% · area: ai-llm
- [OpenCode](https://opencode.ai/) — Open-source coding agent that lets you swap the model · area: ai-llm
- [Antigravity](https://antigravity.google/) — Google's agentic IDE from the former Windsurf team · area: ai-llm
- [JetBrains Junie](https://www.jetbrains.com/junie/) — JetBrains' coding agent · area: ai-llm
- [Zed](https://zed.dev/) — Fast editor with agentic workflows · area: ai-llm
- [Windsurf](https://windsurf.com/) — AI IDE now run by Cognition · area: ai-llm
- [Amp](https://ampcode.com/) — Model-agnostic coding agent with an ad-supported free tier · area: ai-llm
- [Augment Code](https://www.augmentcode.com/) — Enterprise-focused coding agent · area: ai-llm
- [Factory](https://factory.ai/) — Agent-native development platform whose agents are called droids · area: ai-llm
- [goose](https://github.com/block/goose) — Block's open-source coding agent · area: ai-llm
- [Warp](https://www.warp.dev/) — Terminal built for working with agents · area: cli-terminal
- [Cline](https://cline.bot/) — Open-source coding agent · area: ai-llm
- [Roo Code](https://roocode.com/) — Open-source AI coding assistant in VS Code · area: ai-llm
- [Continue](https://www.continue.dev/) — AI checks run on every pull request · area: ai-llm

## Worth learning next

- Try the split-screen workflow (agent in the terminal, IDE for review) on a real backend change and note where review time goes.
- Compare one open, model-swappable agent (OpenCode) with Claude Code on the same task to judge lock-in versus quality.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/ai-tooling-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb4787b9102b01)
