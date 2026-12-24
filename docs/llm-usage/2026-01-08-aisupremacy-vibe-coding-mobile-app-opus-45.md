---
title: "Vibe coding a mobile app with Claude Opus 4.5"
source: "AI Supremacy"
date: 2026-01-08
topic: llm-usage
tags: [vibe-coding, claude-code, react-native, plan-mode, coding-agents]
link: "https://www.ai-supremacy.com/p/vibe-coding-a-mobile-app-with-claude-opus-4-5"
gmail_thread: "19b9d1b77592348b"
---

## Summary

Michael Spencer opens with a bullish take on Anthropic and Claude Opus 4.5 (pricing, plans, IPO speculation), then hands over to Jeff Morhous (The AI-Augmented Engineer), who builds a minimal iPhone breathwork app ("478 Relax") with Claude Code and Opus 4.5 without writing code himself. The walkthrough covers installing Claude Code, picking the model, planning in plan mode with clarifying questions, auto-accepting edits on a throwaway project, and fixing the first-pass bugs. Treat the Opus "feature" list in the intro with care: several claims (hierarchical attention, 500K-token tracking, "4.7x more code") are not in Anthropic's own announcement, which lists a 200K context window.

## Key takeaways

- Workflow that worked: plan first (Shift+Tab into plan mode), give one detailed spec prompt covering UI, timing and settings, answer Claude's multiple-choice clarifying questions, review the plan, then implement.
- Auto-accept edits only on a fresh, low-stakes project; on real codebases keep review and version control.
- Stack choice matters for agents: React Native + Expo is well represented in training data, so it is a safe default for a first mobile app built with an agent.
- First pass was close but had four bugs (late "inhale" label, missing start hint, haptics toggle ignored, no sound); each was fixed in follow-up turns. One bug came from the author's own prompt (haptics during the countdown), a reminder that spec errors become code errors.
- "ultrathink" in a Claude Code prompt asks for more reasoning on a hard bug, at the cost of more tokens.
- Opus 4.5 is slow and expensive relative to other models, so it hits plan limits faster; the trade-off is fewer retries on complex work.
- Anthropic's numbers: $5 / $25 per million input/output tokens (a third of Opus 4.1), and an effort parameter where medium effort matches Sonnet 4.5's best SWE-bench Verified score with 76% fewer output tokens.

## Links

- [The AI-Augmented Engineer](https://www.augmentedswe.com/) — Jeff Morhous's newsletter on using AI tools to write software and grow a career; the guest author of this post.
- [Introducing Claude Opus 4.5](https://www.anthropic.com/news/claude-opus-4-5) — Anthropic's announcement: state of the art on SWE-bench Verified, leads 7 of 8 languages on SWE-bench Multilingual, $5/$25 per million tokens, an effort parameter that trades capability for cost, plus context compaction, advanced tool use, subagents, and Claude Code plan-mode and desktop upgrades.
- [Claude Code](https://claude.com/product/claude-code) — Product page: an agent that reads the codebase, edits files and runs commands from the terminal or IDE, and can be driven from desktop, Slack, web or mobile on macOS, Linux and Windows.
- [The 5 Claude Skills Every Digital Product Creator Needs](https://www.ai-supremacy.com/p/the-5-claude-skills-every-digital-creator-needs-agent-orchestration-context-engineering) — Bonus guide arguing Claude Code marks a move to agentic AI and that context engineering will need fluency with it; the five skills themselves are paywalled. (not read: paywall)
- [Building a mobile app with Claude Code](https://www.augmentedswe.com/p/building-a-mobile-app-with-claude) — Earlier build of an iPhone task manager for time blindness with Claude Code, React Native and Expo, starting in plan mode; claims personal apps now take single-digit hours. Rest of the build is paywalled.
- [How I vibe coded an iPhone app that I now use every day](https://www.augmentedswe.com/p/how-i-vibe-coded-an-iphone-app-that) — The "Simple Meds" medicine tracker built in React Native with no prior React Native experience, because existing apps were subscription-heavy or vague on privacy; the preview shows ChatGPT used for initial setup, the rest is paywalled.
- [Everything new in GPT-5.1-Codex-Max](https://www.augmentedswe.com/p/gpt-5-codex-max) — OpenAI's new frontier agentic coding model in Codex, described as faster with about 30% better token efficiency; details paywalled.
- [Anthropic says software engineering is done (it's not)](https://www.augmentedswe.com/p/ai-augmented-software-engineering) — Argues the "done" claim is overblown: the work is shifting from typing syntax to defining problems, designing architecture and coordinating agents, and AI raises the bar rather than letting engineers coast.
- [Artificial Analysis](https://artificialanalysis.ai/) — Independent benchmarks comparing models and API providers on quality, price, speed and latency.
- [Claude devs hit usage limits (The Register)](https://www.theregister.com/2026/01/05/claude_devs_usage_limits/) — Report on developers hitting unexpected Claude usage limits as usage grows. (not read: failed)
- [Prompting best practices for Claude 4 models](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-4-best-practices) — Anthropic docs: be explicit about output and the reason for each constraint, give 3-5 diverse examples in tags, separate prompt parts with XML tags, put long documents before the question, phrase agentic asks as actions, and use adaptive thinking with an effort setting instead of fixed thinking budgets.
- [SpaceX, OpenAI and Anthropic could IPO this year (CNBC)](https://www.cnbc.com/2026/01/06/space-x-openai-and-anthropic-could-ipo-this-year-but-is-it-willing-to-pay.html) — Market piece on possible 2026 IPOs of large AI companies. (not read: failed)
- [xAI raises $20 billion from Nvidia, Cisco and others (CNBC)](https://www.cnbc.com/2026/01/06/elon-musk-xai-raises-20-billion-from-nvidia-cisco-investors.html) — Funding news cited for Nvidia's stake in xAI. (not read: failed)

## Packages and tools

- [Claude Code](https://claude.com/product/claude-code) — Anthropic's terminal coding agent; installed with a one-line script, `/model` switches models, Shift+Tab enters plan mode, plan mode now asks interactive clarifying questions. · area: ai-llm
- [Claude Opus 4.5](https://www.anthropic.com/news/claude-opus-4-5) — Anthropic flagship model used for the build; $5/$25 per million tokens with an effort parameter. · area: ai-llm
- [React Native](https://reactnative.dev/) — Cross-platform mobile framework used for the iOS app. · area: frontend-ui
- [Expo](https://expo.dev/) — Tooling and runtime on top of React Native used to scaffold and run the app. · area: frontend-ui
- [Cursor](https://cursor.com/) — AI code editor named as the alternative way to use Claude models; the author prefers Claude Code's hands-off agent loop for this build. · area: ai-llm
- [Node.js](https://nodejs.org/) — Listed as a prerequisite in the setup steps. · area: runtime
- [NotebookLM](https://notebooklm.google.com/) — Google's source-grounded notebook, mentioned in the author's related post on using it to learn. · area: ai-llm

## Worth learning next

- A repeatable plan-mode spec template for Claude Code on Node.js services (requirements, acceptance checks, what not to touch).
- Opus effort levels vs Sonnet for cost control when agents run long tasks.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/vibe-coding-a-mobile-app-with-claude-opus-4-5
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9d1b77592348b)
