---
title: "How a Leading Venture Capitalist uses AI Agents [Guest]"
source: "Artificial Intelligence Made Simple"
date: 2026-03-27
topic: llm-usage
tags: [claude-code, personal-agents, context-engineering, agent-permissions, prompt-injection, automation]
link: "https://www.artificialintelligencemadesimple.com/p/how-a-leading-venture-capitalist"
gmail_thread: "19d2beba00a3a3e2"
---

## Summary

A guest post by investor James Wang on the personal agent setup he runs with Claude Code, and why it beats both "help me with X" chats and OpenClaw-style do-everything bots. A launchd job runs headless Claude Code each morning to build a briefing from email, calendar, CRM and task manager; a monitored folder turns meeting recordings plus pitch decks into classified summaries; a tmux session reachable over WireGuard captures articles into DEVONthink; and a research-plus-drafting agent writes junior first drafts from his own "blessed canon". The lessons: context does the heavy lifting, every workflow needs repeated iteration of its instructions, and the security risk (prompt injection, exfiltration) is real enough that most people should stay on the cautious side.

## Key takeaways

- Run unattended agents headless with an explicit allow/deny list: `claude -p "<prompt>" --output-format text --max-turns 25` plus `.claude/settings.json` that allows only specific MCP tool prefixes and writes to one folder, and denies `Bash(*)` and writes to `~/.claude`.
- Give scheduled agents no web access: feed news in by forwarding chosen emails, because landing on arbitrary pages is the main prompt-injection path; pick MCP servers whose scope is narrow (Gmail's MCP can draft but not send).
- Context is the product: his 17-meeting, 8.5-hour conference was turned into a 30-page manager report in a few hours (about a million tokens) only because the agent had recordings, decks, voice memos, policy docs and a pre-written EVALUATION.md of criteria.
- Classify first, then summarise by type: meeting pipeline transcribes (Deepgram), reads attached docs, classifies the meeting, asks who unclear speakers are, then dispatches one subagent per meeting with a type-specific summary guide.
- Treat CLAUDE.md as living: when output misses, ask the agent to diagnose the miss and update its own instructions; good instructions run to pages, not paragraphs.
- Model choice: he uses Opus for planning and chat but Sonnet or Haiku for Claude Code execution, because code is the most error-tolerant case thanks to tests and PR review.

## Links

- [How to Miss by a Mile: An Alternative Look at Uber's Potential Market Size](https://abovethecrowd.com/2014/07/11/how-to-miss-by-a-mile-an-alternative-look-at-ubers-potential-market-size/) — Bill Gurley's 2014 rebuttal to a valuation that put Uber at $17B, used here to argue you can't judge a new technology without using it; summary from the issue. (not read: fetch limit)
- [Claude Code Remote Control (docs)](https://code.claude.com/docs/en/remote-control) — Anthropic's feature for connecting to a running Claude Code session from the web or another device, which the author says replaces his tmux plus WireGuard setup for most people; summary from the issue. (not read: fetch limit)
- [Prompt injection series (Simon Willison)](https://simonwillison.net/series/prompt-injection) — Simon Willison's writing on why LLMs can't be fully protected from malicious instructions in content they read; summary from the issue. (not read: fetch limit)
- [OpenClaw AI supply-chain risk (Unit 42)](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) — Matched by search to the issue's point that many auto-installable OpenClaw skills are malicious. (not read: fetch limit)
- [Researchers find 341 malicious ClawHub skills](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) — Report on malicious skills in OpenClaw's skill registry, matched by search to the same point. (not read: fetch limit)
- [Jack Dorsey's Block cuts roughly 50% of jobs as it embraces AI](https://www.euronews.com/2026/02/27/jack-dorseys-block-cuts-roughly-50-of-jobs-as-it-embraces-ai-and-shares-jump) — The layoff the author cites when discussing AI's effect on jobs; matched by search. (not read: fetch limit)
- GitHub repo with every human and AI draft of this article — Shows how the agent's first draft compares with the published piece. (not read: link not resolved)
- "The Boring Phase of AI" and "AI as a Partner, Not a Replacement" (James Wang) — The author's earlier pieces on AI shifting from chat to doing real tasks and on using AI as a writing aid. (not read: link not resolved)
- Citrini Research thought piece on a people-less future — Cited as having moved stocks; the author disagrees with it. (not read: link not resolved)
- CODER (Alejandro Piad Morffis) — The writing-agent setup that inspired the author's drafting workflow. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/overview) — Used headless in prompt mode (`-p`) with a per-folder CLAUDE.md and settings.json as a general automation runner, not just for coding. · area: ai-llm
- [Deepgram](https://deepgram.com/) — Speech-to-text API chosen over local Whisper for privacy and noise handling. · area: ai-llm
- [DEVONthink](https://www.devontechnologies.com/apps/devonthink) — Personal document database used as the agent's research corpus and read-later inbox. · area: utilities
- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer that keeps the agent session alive for remote access. · area: cli-terminal
- [WireGuard](https://www.wireguard.com/) — VPN used to reach the home machine running the agent. · area: http-networking
- [Blink Shell](https://blink.sh/) — iOS SSH client used to connect to the session from a phone or iPad. · area: cli-terminal
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent the author warns against running without deep understanding. · area: ai-llm

## Worth learning next

- Write a least-privilege `.claude/settings.json` for one scheduled job (allow named MCP tools, deny Bash and network).
- Simon Willison's "lethal trifecta" (private data, untrusted content, external communication) as a design check for any agent you wire up.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-a-leading-venture-capitalist
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2beba00a3a3e2)
